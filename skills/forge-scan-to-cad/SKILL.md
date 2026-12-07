---
name: forge-scan-to-cad
description: Use photos as modeling references or reconstruct a 3D scan or point cloud as an editable One Small Forge CAD model. Use for scan-based reverse engineering, refining a reconstruction, or comparing CAD with its scan from matched angles.
---

# 3D scan to editable CAD

Use the scan to identify the part's design. Use One Small Forge (OSF) to build and render editable features and export the reviewed solid. Read `aimodeler guide` or call `get_modeling_guide` for the installed feature syntax. For an existing project, inspect the current revision, the last draft the user saw, and saved viewer marks before editing.

## Establish a common frame

- Keep the original scan, textures and material files together. Work from a copy for cleanup and alignment. Record the source, units, any known physical measurement, and attribution when sharing a scan. An STL can have no unit information. Ask for a dimension if actual fit depends on it. Otherwise state the scale assumption.
- Choose a stable origin and axes, such as a resting plane and a spindle centerline. Save one transform from source coordinates to CAD millimeters. Check handedness against an asymmetric feature or readable lettering. Apply that transform to the whole reference once and reuse it on later drafts.
- Inspect both sides, top, underside and both ends before deciding what each feature is. Add a three-quarter view for context and close-ups where views disagree. For partial scans, record which surfaces were captured. Sparse points can support an envelope while leaving small openings or lettering unresolved.

## Use photos and sections in OSF

For a photo set, use `list_photo_references` to find existing IDs and `add_photo_reference` to embed missing JPEG or PNG shots. Use `render_photo_overlay` with opacity zero to see an unaligned photo. Identify a measured dimension for scale and draft the main CAD shapes. Record which sides and depths the photos actually show. A folder of photos does not automatically generate a mesh.

Use the viewer's **Photo references** panel or `align_photo_reference` to match CAD points to the photo. Each pair contains `world` (XYZ millimeters) and `uv` (XY fractions from the top left of the oriented photo). Supply the previously listed pairs when editing. Use at least six points spread across different faces and depths. Check the reported RMS error in preview pixels and inspect details outside the selected points. Keep those pairs fixed while comparing drafts. Call `render_photo_overlay` with the photo ID, exact draft ID and desired opacity. For a scan, use `render_scan_section` with a triangulated OBJ, an optional 4×4 source-to-CAD matrix, an axis and a plane offset in millimeters. The same tools are available as `aimodeler photo-overlay` and `aimodeler scan-section`.

## Rebuild the part in passes

1. **Choose the fidelity the user wants.** For a clean model, recover the intended planes, axes, tapers and repeated features. For an as-scanned model, preserve measured irregularities that matter to the task. In both cases, keep track of measured dimensions, scan-derived estimates and design choices. Use OSF's estimated parameter source for inferred values.
2. **Build the main shapes first.** Pick sections where the geometry changes direction, width or radius. Use an extrusion for a flat-sided housing, coaxial cylinders or cones for turned parts, and a smooth bicubic NURBS loft (`spline` sections or `"smooth_profile": true` with `"ruled": false`) across deliberate stations for a contoured grip or ergonomic shell. Avoid `ruled: true` polygon lofts on smooth organic surfaces—they produce flat degree `(1, 1)` quads that show facets in STEP and direct NURBS Studio renders. Place section points consistently around each ring; adding many slices through noisy plastic can turn smooth shoulders into ripples. When adding recesses or mounted details to a smooth NURBS shell, pre-union overlapping cutters and keep blind floors cleanly inside sloping walls. Decide which pieces should move or remain distinct before combining solids.
3. **Check all sides of the first draft.** For each visible discrepancy, identify the view and the feature that could explain it. Check the cross-section perpendicular to the suspected edge. A dark patch can be ink, shadow or a recess. Look for a depth change in the mesh or a second view before cutting a hole. Keep unobserved depths and internals explicitly uncertain.
4. **Add the identifying details.** Model joints, recesses, vent dividers, fasteners and grip boundaries as features. Use patterns for repeated openings. Check opposite sides individually before mirroring. For lettering, inspect the untextured scan or a cross-section for a raised stroke or engraved groove. Keep flat stickers, printed dial numbers and fine print in the reference artwork. If depth is unclear, leave the marking out of the solid. Model a physical badge rim or label pocket separately from the ink on it. Add relief to a flat marking only when the user explicitly asks for embossing or engraving.
5. **Recheck the exact draft.** Use the same views, alignment, scale and crop as the earlier comparison. Correct one region at a time and inspect the other views for side effects. A revised side outline can conceal an oversized grip in the end view.

On the YCB drill, the side view suggested a battery button. The rear view showed a hex driver bit clipped across the heel. The underside photo also showed a printed model ID. In a printable reconstruction, model the bit and clip and keep the printed ID in the reference artwork.

For a new part, describe the named parameters, solid features and final result in OSF design JSON, then run `aimodeler init part.osf --design design.json`. For a revision, start from the inspected design, change the relevant features and run `aimodeler draft part.osf --base REVISION --design design.json --summary "Describe the change"`. Use the returned draft ID for every check, render and export. The MCP equivalents are `create_project` and `propose_edit`.

## Make a fair comparison

Put the original scan beside OSF CAD at the same orthographic camera, physical scale, center, orientation and crop. Keep that frame across revisions. Independent auto-fit can make an undersized part appear correct. Inspect the textured scan for markings and the untextured surface or section for depth.

The installable skill includes [compare_views.py](scripts/compare_views.py). It renders six scan/CAD pairs into one PNG using OSF Studio for the CAD. Supply a single-surface OBJ, PLY or STL in the CAD frame. For a single-atlas OBJ, pass its original texture. For raw scan coordinates, pass a JSON matrix with four rows of four numbers such that `[x_mm, y_mm, z_mm, 1] = matrix × [x_scan, y_scan, z_scan, 1]`. Without the matrix the helper assumes the scan already uses CAD axes and millimeters. For a point cloud, use the registered points for inspection and give the helper a surface reconstruction when one is justified.

Run the helper from the installed skill directory with Python, NumPy, Pillow 10.1 or newer, and VTK.

```sh
python scripts/compare_views.py scan.obj part.osf --draft DRAFT_ID \
  --texture atlas.png --transform scan-to-cad.json --output six-views.png
```

Use `--revision NUMBER` for a saved revision or `--forge /path/to/aimodeler` for an executable outside PATH. The helper keeps the camera centered on the scan. Use the same `--span-mm` on every draft if you override the framing. With MCP alone, use `render_studio` on the selected draft for `front`, `rear`, `left`, `right`, `top` and `bottom`. Register the reference views to the CAD camera before overlaying or measuring them. Keep perspective photos labeled as approximate comparisons.

## Verify and deliver

- Run `aimodeler check part.osf --draft DRAFT_ID` and inspect solid validity, expected piece count, fit checks and relevant warnings. Export that draft with `aimodeler export-step part.osf --draft DRAFT_ID --output part.step`. Reopen it with `aimodeler inspect-step part.step` and check the bodies. Apply a reviewed draft after the user approves it.
- For a closer-fit request, compare registered silhouette masks using intersection area divided by union area. Inspect the mismatch locations. Opposite orthographic views share a silhouette but expose different surface details. Where surface fit matters, report a regional median and 95th-percentile scan-to-CAD distance in millimeters from the same samples on each revision. Silhouette overlap alone cannot verify recess depth, interior geometry or physical fit.
- Share the editable project and draft ID, the requested export, the matched comparison, and the remaining visible differences. For a repeat side-by-side, reproduce the user's original three-quarter framing as well.
