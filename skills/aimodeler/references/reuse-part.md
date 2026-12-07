# Find and reuse a part from the shape library

Use the local library for standard shapes such as brackets, panel joints, rails, hinges, latches, knobs, pulls, feet, sleeves, clips, and cable guides. The reusable families are editable `.osf` projects. Search by the job and the shape. Put required dimensions, opening size, screw spacing, or the kind of connection in `filters`.

The household category names are Furniture joints, Feet, wheels and protection, Knobs, pulls and controls, Hinges, latches and stops, Storage and organization, Wall, doors and windows, Kitchen and bath, Cable and panel routing, Garden and hose fittings, and Stock and building profiles.

For a mating feature, load `verify-fit` and record the required fit before selecting dimensions or resizing a library part. Use its published dimensions as starting values and check the rebuilt copy against the recorded fit.

## Find a drawer pull that fits a measured screw pattern

Call `search_parts` with the measured spacing in millimeters.

```json
{
  "query": "two-post drawer pull",
  "filters": {
    "category": "Knobs, pulls and controls",
    "bolt_spacing_mm": 128,
    "mount_hole_count": 2
  }
}
```

- `default_match` means the published dimensions and other facts meet the supplied filters.
- `needs_resize` gives parameter changes to try. Read the tested values and rebuild the requested size before using it.
- `text_match` is a result by name, use, or shape. Check any required dimensions.
- `partial_match` lists requirements that differ or are missing. Use `include_references: true` when looking for design ideas in the extra bracket projects.

Call `get_part` with the returned `part_id` and `version`. Read `preview_uri` for the image and `asset_uri` for the pinned source through MCP resources. Check the parameter names and defaults. For this pull the default screw spacing is 96 mm, and the resize suggestion sets `pitch` to 128 mm.

Call `instantiate_part` with the part ID, version, a new workspace filename, and any parameter changes.

```json
{
  "part_id": "two-post-drawer-pull",
  "version": 1,
  "project": "drawer-pull.osf",
  "parameters": {"pitch": 128}
}
```

Use the rebuilt copy and its revision for further edits and measurements. Keep independent dimensions such as screw diameter, post width, and spacing as separate parameters. Use the regular edit workflow if the job calls for changing a feature beyond the exposed parameters.

Use `place_parts` with two compatible named connections from pinned workspace revisions to check one pose. Use `check_assembly` for more parts or explicit positions. Include screw paths to check clearance and mating references to measure alignment. For equipment and hardware labeled as envelopes, use the part to plan space and compare the model against the item you intend to use.
