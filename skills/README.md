# One Small Forge skill guide

Choose a skill below to see what you need and try a sample prompt. Each `SKILL.md` contains the full instructions an agent follows. You can read the files in your browser.

- For hosted Forge, connect your agent and sign in to your Forge account. The Claude Code plugin includes **One Small Forge CAD**. [Forge Connections](https://onesmallforge.com/connections) · [Claude Code install](../README.md#install-in-claude-code)
- For a local workflow, open One Small Forge and connect your agent to the local MCP server or CLI. Copy the whole skill folder into your agent’s skills directory so its reference files and optional scripts stay together. For example, use `.claude/skills/` in a Claude Code project.

## One Small Forge CAD

Use the hosted connection to build and preview a part, review a draft before saving it, and export a saved revision as STEP or plain 3MF.

> Make a spacer with a 30 mm outside diameter, a centered 6 mm through-hole, and a 12 mm height. Show me the dimensions and a Studio preview.

[Read the CAD skill](one-small-forge-cad/SKILL.md)

## One Small Forge modeling

Use the desktop app or CLI to work on an editable `.osf` project. The skill includes guides for reusing parts, editing features, checking fit, and preparing an export.

> Open my bracket project. Check the saved revision and marks, then show me a draft with the mounting holes 2 mm farther apart.

[Read the modeling skill](aimodeler/SKILL.md) · [Browse its reference guides](aimodeler/references/)

## Model styling

Use Studio with a hosted or local project to choose materials, preview colors, and render the exact draft.

> Give the base a satin finish and use a darker finish on the grip. Show me a Studio render before saving the draft.

[Read the styling skill](forge-style-model/SKILL.md)

## Scan to CAD

Use One Small Forge locally to reconstruct a part from photos, a 3D scan, or a point cloud. The optional six-view comparison script needs Python, NumPy, Pillow 10.1 or newer, and VTK.

> Rebuild this scan as editable CAD. Align it to the resting face and compare the scan with the draft from six matching angles.

[Read the scan-to-CAD skill](forge-scan-to-cad/SKILL.md)

## Video reference

Start with a walkaround clip or a set of photos. Keep the original video local. FFmpeg is optional for making a contact sheet and extracting frames.

> Pick clear front, side, and rear frames from this clip. Use my measured width to scale the model and show me where you had to estimate.

[Read the video-reference skill](forge-video-reference/SKILL.md)
