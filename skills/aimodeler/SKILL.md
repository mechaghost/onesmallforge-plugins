---
name: aimodeler
description: Find and reuse parts from the One Small Forge shape library. Build, edit, fit-check, and export parametric .osf and STEP models.
---

# One Small Forge

Work in millimeters. Pick the guide for the current task. Load it with `get_agent_skill({"name":"..."})` or read the linked file. For feature syntax, pass a feature type as `topic` to `get_modeling_guide` or run `aimodeler guide --topic sweep` with the feature type you need.

Use Studio for images you share with the user. Use dimensioned previews, sections, surface inspection images, and build-plate previews for your checks. Report dimensions and findings in chat.

For agent-chosen colors, finishes, or community cover renders, use `get_agent_skill({"name":"forge-style-model"})` or load the [model styling skill](../forge-style-model/SKILL.md).

Use true CAD curves for intended rounded or organic geometry—sketch arcs/circles, circular sweeps, and smooth bicubic NURBS lofts (`spline` sections or `smooth_profile: true` with `ruled: false`). Read `get_modeling_guide` with topic `curves` or `loft` for examples, then check the finished CAD edges and faces around each curve.

For a common shape or household fitting, start with the local part library. It has 200 reusable families, including stock, brackets, joints, pulls, hinges, feet, clips, and cable guides. Use `search_parts` (`aimodeler search-parts`) with the job and any required dimensions. Load `reuse-part` for examples of finding, resizing, and placing a library part.

| Task | Guide name |
| --- | --- |
| Plan FDM orientation, tolerances, and mass-production rules | [design-for-fdm](references/design-for-fdm.md) |
| Find a shape, resize it, or use it in an assembly | [reuse-part](references/reuse-part.md) |
| Build from measurements, drawings, or photos | [model-part](references/model-part.md) |
| Change a saved part, STEP model, or marked edge | [edit-part](references/edit-part.md) |
| Check shape, transitions, and finishes against a request | [review-shape](references/review-shape.md) |
| Define how mating parts should fit, then check dimensions and motion | [verify-fit](references/verify-fit.md) |
| Deliver STEP or prepare a print export | [prepare-export](references/prepare-export.md) |
| Rebuild from a 3D scan | `forge-scan-to-cad` |

## Verify while working

1. Write down the requested change, what must stay in place, and the evidence you can check. Before creating or changing a mating feature, load `verify-fit` and record the intended fit and acceptance criteria. Mark inferred measurements as estimated.
2. For an existing project, start with `get_project_context` (`aimodeler project-context PROJECT.osf`). It reads the saved revision, feature names, parameters, and marks without a CAD build. Request detailed topology when the edit needs a geometric reference. For a new design, build the main shape first and check the dimensions that drive the rest of the model.
3. Read `propose_edit.verification` as soon as the draft builds. For a saved revision or draft, use `quick_check_model` (`aimodeler quick-check PROJECT.osf [--draft ID]`). Check bounds, size changes, piece count, and any drawing or hole failures before rendering. Quick checks can rebuild a cold model. On older servers, use `get_project_summary`, `get_selection`, and the existing draft report.
4. Follow the task guide for the checks listed under `not_run` that matter to this request. Use `render_viewport` for a quick view or measurements and `render_surface_inspection` for shape changes. Review the exact draft and show the relevant evidence. Apply the reviewed draft only with user approval. If the base revision advanced, recheck the target on the current revision.

## Publish to the hosted gallery

A public release requires a STEP or plain 3MF download of the saved revision and a license the owner can grant. Ask for the license if it is unclear. Use `CC0-1.0` when the owner authorizes CC0 or asks for the most open option. Keep the source license and credits for remixes.

Read `get_gallery_publish_review`. Export the revision if you need a new download, then pass its export ID and the license to `prepare_gallery_change`. For updates on the same revision, keep the existing licensed downloads when appropriate. Apply the exact prepared change if Forge returns `ready_to_apply`. If approval is required, give the owner the private review link and wait for them to approve before calling `apply_gallery_change`. Check the public listing for the intended license and working download.
