"""Render a registered six-view scan/CAD sheet. See SKILL.md for alignment and inputs."""
import argparse
import json
import math
from pathlib import Path
import subprocess
import tempfile

import numpy as np
from PIL import Image, ImageDraw, ImageFont
import vtk
from vtk.util.numpy_support import numpy_to_vtk, vtk_to_numpy


# One Small Forge view names, directions toward the camera, and camera up axes.
VIEWS = [
    ("front", (0, -1, 0), (0, 0, 1)), ("rear", (0, 1, 0), (0, 0, 1)),
    ("left", (-1, 0, 0), (0, 0, 1)), ("right", (1, 0, 0), (0, 0, 1)),
    ("top", (0, 0, 1), (0, 1, 0)), ("bottom", (0, 0, -1), (0, -1, 0)),
]
TILE = 512
BACKGROUND = (242, 242, 242)


def load_scan(path, transform_path):
    readers = {".obj": vtk.vtkOBJReader, ".ply": vtk.vtkPLYReader, ".stl": vtk.vtkSTLReader}
    reader_class = readers.get(path.suffix.lower())
    if reader_class is None:
        raise ValueError("Supply an OBJ, PLY or STL triangle mesh.")
    reader = reader_class()
    reader.SetFileName(str(path))
    reader.Update()
    mesh = reader.GetOutput()
    if not mesh.GetNumberOfPoints() or not mesh.GetNumberOfPolys():
        raise ValueError(f"No surface found in {path}")
    if transform_path:
        matrix = np.array(json.loads(transform_path.read_text()), dtype=float)
        if matrix.shape != (4, 4) or not np.isfinite(matrix).all() or not np.allclose(matrix[3], [0, 0, 0, 1]):
            raise ValueError("Expected a finite 4 x 4 affine scan-to-CAD matrix.")
        linear = matrix[:3, :3]
        gram = linear.T @ linear
        scale_squared = np.trace(gram) / 3
        if scale_squared <= 0 or not np.allclose(gram / scale_squared, np.eye(3), atol=1e-6):
            raise ValueError("Registration supports rotation, translation and one uniform unit scale.")
        points = vtk_to_numpy(mesh.GetPoints().GetData()).astype(float)
        mesh.GetPoints().SetData(numpy_to_vtk(np.ascontiguousarray(points @ linear.T + matrix[:3, 3]), deep=True))
        # Input normals are in the original frame. Let the renderer use the transformed faces.
        mesh.GetPointData().SetNormals(None)
        mesh.GetCellData().SetNormals(None)
    return mesh


def scan_actor(mesh, texture_path):
    mapper = vtk.vtkPolyDataMapper()
    mapper.SetInputData(mesh)
    actor = vtk.vtkActor()
    actor.SetMapper(mapper)
    if texture_path:
        if mesh.GetPointData().GetTCoords() is None:
            raise ValueError("The scan has no UV coordinates for the supplied texture.")
        with Image.open(texture_path) as source:
            pixels = np.asarray(source.convert("RGB"))
        height, width = pixels.shape[:2]
        data = vtk.vtkImageData()
        data.SetDimensions(width, height, 1)
        data.GetPointData().SetScalars(numpy_to_vtk(np.ascontiguousarray(pixels[::-1].reshape(-1, 3)), deep=True))
        texture = vtk.vtkTexture()
        texture.SetInputData(data)
        texture.InterpolateOn()
        actor.SetTexture(texture)
        mapper.ScalarVisibilityOff()
        actor.GetProperty().LightingOff()
    else:
        colors = mesh.GetPointData().GetScalars()
        if colors and colors.GetNumberOfComponents() in (3, 4):
            mapper.SetColorModeToDirectScalars()
        else:
            mapper.ScalarVisibilityOff()
            actor.GetProperty().SetColor(0.67, 0.69, 0.71)
    return actor


def reference_image(window, renderer, center, span, direction, up):
    camera = renderer.GetActiveCamera()
    camera.SetFocalPoint(*center)
    camera.SetPosition(*(center + direction * span * 2))
    camera.SetViewUp(*up)
    camera.ParallelProjectionOn()
    camera.SetParallelScale(span / 2)
    renderer.ResetCameraClippingRange()
    window.Render()
    capture = vtk.vtkWindowToImageFilter()
    capture.SetInput(window)
    capture.ReadFrontBufferOff()
    capture.Update()
    pixels = vtk_to_numpy(capture.GetOutput().GetPointData().GetScalars())
    return Image.fromarray(pixels.reshape(TILE, TILE, -1)[::-1].copy()).convert("RGB")


def register_studio(image, cad_center, cad_extent, center, span, direction, up):
    # Studio's orthographic Camera::fit centers projected bounds and fills 84% of its square.
    if image.width != image.height:
        raise ValueError("Expected a square OSF Studio render.")
    right = np.cross(up, direction)
    cad_span = max(cad_extent @ abs(right), cad_extent @ abs(up)) / 0.84
    native_scale = image.width / cad_span
    ratio = native_scale * span / TILE
    delta = center - cad_center
    x = image.width / 2 + native_scale * (delta @ right) - ratio * TILE / 2
    y = image.height / 2 - native_scale * (delta @ up) - ratio * TILE / 2
    return image.transform((TILE, TILE), Image.Transform.AFFINE, (ratio, 0, x, 0, ratio, y),
                           resample=Image.Resampling.BICUBIC, fillcolor=BACKGROUND)


def compare(args):
    inputs = [args.scan, args.project, args.texture, args.transform]
    if args.output.suffix.lower() != ".png" or any(args.output.resolve() == path.resolve() for path in inputs if path):
        raise ValueError("Choose a comparison PNG distinct from the input files.")
    mesh = load_scan(args.scan, args.transform)
    bounds = np.array(mesh.GetBounds()).reshape(3, 2)
    center = bounds.mean(axis=1)
    span = args.span_mm if args.span_mm is not None else np.ptp(bounds, axis=1).max() / 0.84
    if not math.isfinite(span) or span <= 0:
        raise ValueError("The shared span must be a positive length in millimeters.")
    selector = ["--draft", args.draft] if args.draft else ["--revision", str(args.revision)]

    def forge(command, *extra):
        result = subprocess.run([args.forge, command, str(args.project), *selector, *extra],
                                check=True, stdout=subprocess.PIPE, text=True)
        return json.loads(result.stdout)

    limits = forge("check")["bounds_mm"]
    low, high = np.array(limits["min"]), np.array(limits["max"])
    required = 2 * np.max(np.abs(np.vstack([bounds.T, low, high]) - center))
    if required >= span:
        raise ValueError(f"Geometry would be clipped. Check registration, or use --span-mm {math.ceil(required / .84)} for all drafts.")

    renderer = vtk.vtkRenderer()
    renderer.SetBackground(*(np.array(BACKGROUND) / 255))
    renderer.AddActor(scan_actor(mesh, args.texture))
    window = vtk.vtkRenderWindow()
    window.SetOffScreenRendering(True)
    window.SetSize(TILE, TILE)
    window.AddRenderer(renderer)
    heading = 35
    sheet = Image.new("RGB", (4 * TILE, 3 * (TILE + heading)), BACKGROUND)
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.load_default(size=19)
    try:
        with tempfile.TemporaryDirectory() as directory:
            for i, (name, normal, vertical) in enumerate(VIEWS):
                direction, up = np.array(normal), np.array(vertical)
                scan = reference_image(window, renderer, center, span, direction, up)
                image_path = Path(directory) / f"{name}.png"
                forge("studio", "--view", name, "--output", str(image_path))
                with Image.open(image_path) as image:
                    cad = register_studio(image.convert("RGB"), (low + high) / 2, high - low,
                                          center, span, direction, up)
                x, y = (i % 2) * 2 * TILE, (i // 2) * (TILE + heading)
                for offset, label, panel in [(0, "Scan", scan), (TILE, "CAD", cad)]:
                    draw.text((x + offset + 12, y + 9), f"{name.title()}  |  {label}", font=font, fill="#293238")
                    sheet.paste(panel, (x + offset, y + heading))
    finally:
        window.Finalize()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(args.output, format="PNG")
    print(f"{args.output}  ({span:.3f} mm per panel, center {center.tolist()})")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scan", type=Path, help="Single surface OBJ, PLY or STL")
    parser.add_argument("project", type=Path, help="OSF .osf project")
    selected = parser.add_mutually_exclusive_group(required=True)
    selected.add_argument("--draft")
    selected.add_argument("--revision", type=int)
    parser.add_argument("--forge", default="aimodeler", help="Path to the OSF executable")
    parser.add_argument("--texture", type=Path, help="Single UV atlas for the scan, typically PNG or JPEG")
    parser.add_argument("--transform", type=Path, help="JSON 4 x 4 matrix mapping scan coordinates to CAD millimeters")
    parser.add_argument("--span-mm", type=float, help="Square panel width. Defaults to the longest scan dimension / 0.84")
    parser.add_argument("--output", type=Path, required=True, help="Comparison PNG")
    args = parser.parse_args()
    try:
        compare(args)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
