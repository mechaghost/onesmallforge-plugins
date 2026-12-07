# Verify dimensions and fit

## Define the fit before modeling

For each critical mating interface, write a short fit specification in the task notes or a file beside the project before choosing feature dimensions. Cover these points.

- **Parts and surfaces.** Name what mates, where it touches, and which directions matter. Record the mating dimensions or ranges and where they came from. Label estimates, including assumed print variation, and record the material, orientation, and print settings when they matter and are known.
- **Behavior.** Say how the user installs, seats, uses, and removes the parts. Identify which motion should be free, which motion should be stopped, and when friction, compliance, or a latch is supposed to hold the part. A joint can slide freely while being installed and need very little play when seated.
- **Acceptance criteria.** State the limits and how to check them. Use both minimum and maximum clearance when binding and looseness both matter. Say whether a gap is per side or total. Specify the allowed seated play by direction, required engagement, and clear or blocked paths as applicable. For friction or snap fits, record the desired effort and retention. Use measured geometry as a proxy where appropriate and leave force and feel for a physical check. State provisional limits and their assumptions when dimensions are missing.

For example, a minifigure should press onto the studs by hand, hold during handling, and pull off by hand. Check stud pitch, contact diameter, lead-in, and engagement against the plan. A SKÅDIS hook should enter the slot, slide down with limited seated play, catch on a straight pull, and release when lifted. It needs separate limits for the installation path and seated position.

## Check the finished design against the spec

- Start with the draft's `verification` or call `quick_check_model` on the exact revision or draft. Read `piece_check`, `hole_measurements`, and `drawing_verification.callouts`. Fix unexpected splits early and set `expected_piece_count` when the design intentionally uses several solids.
- For a drawing requirement, compare measured geometry with the requested value and tolerance. Report failed and unverified required dimensions with their reasons. Read `drawing_verification.estimated_parameters` before reporting fit. Matching an estimated target confirms the model's size. Confirm the target from a stated dimension or independent measurement before claiming real fit.
- For mounting holes, use a `hole_pair` on the spacing dimension. Check both diameters and center spacing. Flag open notches, missing or ambiguous openings, and out-of-tolerance values. Use `check_model` with a separate clearance cylinder for the required screw depth. The early review leaves clearance probes and wall sampling for this next check.
- For library copies, use the returned named connections and revisions with `place_parts` to check one pose. Search filters describe the published default. Check the rebuilt copy for the dimensions and fit needed in your assembly.
- For an assembly, keep referenced files inside the configured workspace and pin the component revisions. Run `check_assembly` and read collision, clearance, and alignment results separately. Give each screw path the mating rims or slot lips and its tolerance. A null result is unknown. Report physical fit only after a physical test.
- Use `check_fit_tolerances` (`aimodeler check-fit-tolerances`) with pinned projects, parameter ranges, clearance bounds, and motion waypoints when fit depends on variation. Check the gap in the relevant position. A wide entry gap can be intentional on a taper. Read individual results. A witnessed obstruction tests capture along the stated motion. A sampled-clear path gives evidence only at the tested poses. Both results describe rigid CAD geometry.
- Compare each criterion with the evidence and report it as met, failed, or unverified. Revise a design that misses its target and rerun the same criteria. If a requirement changes, record why. Keep physical fit pending until there is physical feedback and record the mating part and print setup when that feedback is available.

## Inspect internal geometry
Use `render_section` for a filled CAD cross-section at a chosen axis and offset. Use `diff_revisions` to see which circular openings moved or changed size in the draft. Use `measure_distance` for the closest points between selected faces, edges, bodies, or assembly components. Curved distances are mesh estimates. Keep independent fit targets in the drawing checks.
