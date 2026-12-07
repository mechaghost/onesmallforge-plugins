# Design for FDM and mass manufacturing

One Small Forge is FDM-first. Plan orientation, load paths, support elimination, and tolerances **before** writing features so printability is built into CAD geometry rather than patched in a slicer. All overhang angles below are measured **from vertical** (`0°` = vertical wall, `45°` = self-supporting limit, `90°` = horizontal ceiling).

## Step 1: Plan before modeling

1. Call `plan_fdm_design` with `part_type` (`enclosure`, `bracket`, `hook`, `lid`, `pin_shaft`, `knob`, `handle`, `organizer`, `mechanism`, `container`, or `general`), `material` (`PLA`, `PETG`, `ABS`, `ASA`, `TPU`, `Nylon`), `production_mode` (`prototype`, `functional`, `mass_production`, or `print_farm_auto_eject`), and any `features` (`snap_fit`, `living_hinge`, `print_in_place`, `threads`, `heat_set_inserts`, `horizontal_holes`, `captive_hardware`, `vents`, `watertight`, `vase_mode`, `multi_part`, `text_logo`, `load_bearing`, etc.).
2. Query `search_fdm_rules` and inspect specific entries with `get_fdm_rule` whenever a part has overhangs, holes, threads, hinges, snap fits, lids, shrink lines, warping, textures, or multi-part joints.
3. Read `aimodeler://fdm-design-guide` when you need quantitative tables, material behavior, nozzle scaling, or orientation matrices.

## Step 2: Lock in orientation and load paths

- Align primary tensile and bending loads **parallel to XY print layers** (`0°`), never pulling across Z-layer seams.
- Print L-brackets, wall hooks, and cantilever snap-fit clips **on their side** so continuous strands wrap around bends.
- For mass-produced open boxes and enclosures, evaluate a **45° single-axis tilt** (slopes floor + front/back walls at 45°, turns side cutouts into self-supporting 45° diamonds) with a small chamfered base strip and a CAD breakaway spine fin.
- Orient cosmetic curved faces vertically (curves in XY) to avoid Z stair-stepping.
- Stabilize tall/thin parts (`H / W_min > 3–4`) by laying flat, adding a breakaway buttress, or sprue-ganging multiples together.
- Split multi-axis loaded or oversized parts (`split`) and join with asymmetric poka-yoke fins-and-slots, 45° dovetails, or compression-first through-bolts.

## Step 3: Author FDM-native OSF features

- **Store print parameters by name:** Keep `wall`, `clearance`, `hole_oversize`, `bottom_chamfer`, and `corner_radius` in `parameters` (using starter defaults from `plan_fdm_design`).
- **First layer & edges:** Keep Z=0 simple (avoid fine text and tiny islands). Add a `0.4–1.0 mm` `45°` bottom chamfer — **never** a bottom `fillet` (for rounded-corner enclosures, build the 45° bottom bevel via a 2-station `loft`). Add `2–4 mm` (small) or `4–8 mm` (large) `fillet` radii to vertical outer corners and `1.5–5 mm` fillets to internal load roots.
- **No cavities, minimum walls & CAD rebar:** Model thick solid volumes (let 15–25% Cubic/Gyroid infill hollow the core) instead of injection-molding thin shells. Keep vertical walls `>= 1.0 mm` (`>= 1.6 mm` enclosures, `>= 2.4 mm` structural) and horizontal floors/roofs `>= 0.8–1.2 mm` (4–6 layers). For slicer-independent local strength on generic farm profiles, cut tiny `0.25–0.45 mm` internal perimeter-forcing voids spaced `2–3 mm` apart along high-stress zones.
- **Support-free overhangs & first-class FDM holes:** Keep overhangs `<= 45°` from vertical. On OSF `hole` features, prefer **zero-bridge `<= 45°` roofs** first: `"profile": "teardrop"` (`flat_top_mm: 0.0`) or `"profile": "peaked_hex"` (vertical flats + exact 45° top/bottom V-peaks, zero 90° ceiling) with `"up": [0,0,1]` in print coords, `"side_nut_slot": {"direction": ..., "depth_from_entry": ..., "roof": "gable"}` (default 45° pitched gable roof, zero 90° flat ceiling), 45° inverted `"countersink"`, `"entry_chamfer_mm": 0.6`, and `"crush_ribs": true` for deformable press-fit ribs. Reserve `"profile": "flat_hex"` and `"counterbore_bridge": "sequential"` / `"sacrificial"` for cases where short straight bridging (`<= 10 mm`) is explicitly acceptable. Keep breakaway CAD sprues `>= 0.45 mm` (`>= 1.15 × nozzle_d`) so slicers never drop them.
- **Compliant tolerances & hardware:** Prefer pointed triangular crush ribs (`0.10–0.20 mm` interference), relief slots, flex tabs, and `0.5–1.5 mm` lead-in chamfers over rigid tight fits. Keep XY clearances per-side (`0.10–0.15` snug, `0.20–0.30` sliding, `0.40–0.50` print-in-place; `+0.05–0.10 mm` PETG) and Z air-gaps at exact integer layer multiples (`0.20 mm` breakaway, `0.40 mm` free PIP). Use OSF `hole` with `fit: "insert"` for serviceable M2–M6 prototypes (opposite-side pull-through when possible), `fit: "tap"` or side-entry nut traps for zero-touch mass production, and direct `thread` only for `>= M8×1.25` metric or `>= 10–12 mm` coarse plastic threads printed vertically (`+Z`).
- **Surface finish & lettering:** Hide layer lines with bold geometric CAD textures (`>= 2–4 mm` pitch), textured PEI show faces, or matte filaments instead of `0.08 mm` layers. Place `text` / `svg` labels on top faces (`0.6–0.8 mm` raised) or vertical side walls (`0.3–0.4 mm` proud max or `0.4–0.6 mm` recessed; use an outward-normal custom sketch `plane` on `-X`/`-Y` faces).

## Step 4: Iterate & verify with toggleable FDM physics and build-plate visual review

1. Set top-level `"expected_piece_count"` on multi-body print-in-place mechanisms or air-gapped CAD supports.
2. Call `recommend_orientation` with your `tension_directions` and toggled goals (`no_supports: true`, `prioritize_strength: true`, `auto_eject: true/false`, `minimize_stair_stepping: true/false`). Built-in profiles (`desktop_04_220`, `farm_04_220`, `bambu_04_256`) work out-of-the-box if no OrcaSlicer preset is imported. Prefer authoring the part directly in its print-bed pose so `.osf`, Studio, and `.3mf` all rest flat on `Z = 0`.
   For a custom rectangular printer, pass `build_volume_mm: [width, depth, height]` to orientation, audit, and strict export. Use an imported printer preset for other bed outlines and excluded areas.
3. Run `audit_fdm` at the chosen orientation with `strict: true` (enforces `<= 45°` with zero 90° flat bridges, toggleable via `checks.allow_bridges` or `enabled: false`) and `include_plate_preview: true` (default in MCP). `audit_fdm` returns BOTH the physics JSON (`review_status: "needs_visual_review"`) AND the **inline build-plate preview PNG**.
4. Inspect the build-plate PNG and use `render_section` if needed to check cavities and fasteners. Verify the part sits flat, side openings have self-supporting roofs, and `plate_support_count` is zero when the design calls for support-free printing. Share the image from `render_studio` at the print orientation and put the print findings in chat.
5. Run `max_edge_finish` when maximizing fillets, and `measure_distance` / `check_assembly` on mating parts.
6. Export the reviewed orientation with `export_3mf` (`orientation: [rx, ry, rz]`, optional `fdm_strict: true` hard export gate in MCP; `--rotate RX RY RZ` in CLI; STEP/IGES require `[0, 0, 0]`). Verify tight mechanical fits on a quick physical test coupon.
