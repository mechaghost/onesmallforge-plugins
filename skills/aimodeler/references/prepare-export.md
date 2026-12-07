# Prepare and verify an export

- Pin the reviewed revision or draft. Check the intended units and output format before committing to an export. Use `export_model` for 3MF, STEP, STL, or OBJ, or use the dedicated export tool. A draft export stays a proposal.
- For mating parts, check the recorded fit requirements against the revision being delivered and report any that failed or remain unverified. Keep the fit requirements and results with the project.
- For STEP, reopen with `inspect_step` where possible and compare valid solid count and bounds with the reviewed version. Report an import size limit or failed readback even if the original CAD passed. Use an independent CAD reader when the task calls for interchange verification.
- For printing, use the user's printer, nozzle, filament, and process settings when available. Use the same profile in `check_model` and `preview_supports` with explicit `tension_directions`. Check sampled walls, bed fit, support count, and missing printer limits early enough to change orientation or geometry; consult `search_fdm_rules` or `design-for-fdm` if overhangs, warping, or layer-alignment issues appear.
- Export the reviewed orientation. Repeat the checks if the draft, profile, or orientation changes. If a mesh export fails, inspect the named issue on that revision and check the corrected draft before exporting again.
- A 3MF export contains geometry. Use the slicer to generate final supports and toolpaths. Report which checks ran on CAD, in a slicer, or on a physical print.
