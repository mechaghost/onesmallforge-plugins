---
name: one-small-forge-cad
description: Build editable CAD parts, preview and approve edits, and export STEP or 3MF with the connected One Small Forge account.
---

# One Small Forge CAD

- Work in millimeters. Ask for dimensions that determine fit and label estimates. Call `get_modeling_guide` for the features you plan to use.
- For an existing project, use `get_project_context` and `get_project_design` to read its saved revision, parameters, features, and marks. Start new parts with `create_project`.
- Before a build, check `get_credit_balance`. Use one new request ID per build and reuse that ID only to retry the same request. Use `get_cad_job` when Forge returns a queued job.
- To edit a saved part, use `propose_edit` and check the draft's measurements. Use `render_viewport` for inspection and `render_studio` for any model image you share. Keep dimensions and notes in chat.
- Show the exact draft and ask before saving it. If the user declines, leave the saved revision alone. When the user approves, use `apply_draft` with the reviewed draft ID. Recheck the base revision if it changed during review.
- Use `export_model` for the saved revision. Use STEP for CAD exchange and plain 3MF for print preparation. Share the download link and name the revision it belongs to.
