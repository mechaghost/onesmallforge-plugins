# Edit an existing part

- Start with `get_project_context`. Confirm the base revision and target feature or saved mark. Identify the parts that must stay in place, such as hole centers or a screen opening. Make a baseline measurement when the edit must preserve size or clearance.

- Before changing a mating feature, load `verify-fit` and record how it should fit. For feedback such as “too loose,” identify the unwanted motion and use the same checks on the base and proposed fit.
- Use parameter changes for a resize and a design draft for feature changes. Use `get_object_detail_summary` when you need face or edge IDs. On a dense model it returns the first 200 faces and edges. Read `topology_summary` for the totals, then pass `near` with a `radius`, `kind`, `curve`, `surface`, or `ids` to read the area you are working on. IDs refer to the revision or draft that returned them. Resolve a saved circular rim with `resolve_mark`, then pass its mark ID to `propose_edge_finish`. Check the intended edge and the requested radius or setback before building.
- For an imported STEP, use `inspect_step` to check units, bounds, and solid count before choosing a solid. Keep its embedded STEP feature in the design and build edits from it.
- Read the proposal's `verification` before rendering. Compare size and piece changes and check named dimensions that must be preserved. If a cut meets a fillet or chamfer, check the finished opening and nearby wall.
- If the project advanced or the selection resolves ambiguously, inspect the current revision and build a new draft from it. Create comparison variants from the same base and give their outputs separate paths.
