---
name: forge-style-model
description: Choose model-specific colors and finishes and render clean One Small Forge Studio images. Use for community model covers, product renders, or requests to let the agent pick the model's look.
---

# Style a model in One Small Forge

Read the current revision, saved marks, and design before styling. Use `get_project_context` and the current design JSON. Use `get_project_design` on hosted Forge or `aimodeler inspect` locally to read the full design. Start from the actual part and its intended use. Keep the CAD and any user-specified colors.

## Choose the look

- Pick a main finish for the largest surface and use a second color or sheen to show a real feature, such as a grip, a row of studs, a mounting face, or a recessed control. Use a third finish only when it helps explain the part.
- Choose where Studio light should catch the part. Use higher roughness for broad matte surfaces and lower roughness for highlights on rims or grips. Use metallic finishes where a metal look suits the part. Keep dark features readable at thumbnail size.
- When styling a set, vary the hue, lightness, and sheen across models while keeping the crop and breathing room consistent. For alternative looks on one model, use the same view so the finishes can be compared directly.

## Draft and render

1. Change only the design's `appearance`. Set `base` to the main finish and use named materials with `color` in **linear RGB**, `roughness`, and optional `metallic`. In an assignment, `within` takes existing solid feature IDs. Forge colors whole faces that fit inside the feature's bounds. Use tight features for accents and check the result for color spilling onto neighboring faces. Later matching assignments take precedence. If a detail has no clean assignment, choose another feature or let the light show that detail.
2. Submit the full design as an appearance-only draft with `propose_edit`, or use `aimodeler draft PROJECT.osf --base REV --design DESIGN.json --summary "Style preview"`. Check the draft verification and compare it to the base revision before rendering.
3. Render the exact draft with `render_studio`. On hosted Forge, pass `project_id` and `draft_id` to render the draft's face colors. On desktop use `material: "project"`, or `aimodeler studio PROJECT.osf --draft ID --material project --output RENDER.png`. A single material preset overrides the face colors. Use Studio's softbox lighting and try a view that makes both the silhouette and the accents readable. Use the GPU path when available for soft shadows and reflective finishes.
4. Inspect the actual PNG at full size and thumbnail size. Check that the accents landed on the intended surfaces, the part fits the frame, and the important details show up. Adjust the draft if needed. Each image shows the model alone on a clean backdrop. **Never bake in text that is not part of the model.** Put titles, notes, dimensions, labels, and watermarks outside the image.
5. Present the preview for review. Apply the exact approved draft when the user asks to save that look.

For example, on the four-stud SKADIS holder, use the shelf body as the base and assign a contrasting finish within `stud_row`. This shows how the four studs work as a group with a single color assignment.

For the appearance schema, see `get_modeling_guide` with topic `appearance` or run `aimodeler guide --topic appearance`.

If the owner wants the styled model public, include a STEP or plain 3MF download of its saved revision and a license they can grant. Check the public listing for both after publishing.
