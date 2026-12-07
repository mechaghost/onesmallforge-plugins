---
name: forge-video-reference
description: Recreate an object in One Small Forge from a walkaround video or a series of photos. The agent picks the views, builds the editable model, and shares the result in chat.
---

# Model from a walkaround video

1. **Pick a few clear views.** Make a contact sheet, then extract stills that answer different questions. On the chair, the front showed the seat outline, the rear showed how the backrest wrapped, the side showed its lean, and a low shot showed the seat thickness and leg taper. Note the timestamps. Watch for reflections and parts hidden by perspective.
2. **Set an approximate size.** Use a real measurement when the user supplies one. Otherwise choose a plausible size and mark the dimensions as estimated. Ask for a measurement only if exact size or fit matters.
3. **Build the main shapes in OSF.** Call `get_modeling_guide` or run `aimodeler guide` for the installed feature syntax. Start with the visible parts and keep the dimensions you may adjust as named parameters. The chair used separate projects for the seat, backrest, and legs. Horizontal sections shaped the cushion, and sections across the width shaped the curved back. For smooth contoured shells, cushions, or grips, use a bicubic NURBS loft (`spline` sections or `"smooth_profile": true` with `"ruled": false`), which uses automatic monotone cubic fitting along the loft axis to avoid foldbacks without falling back to faceted ruled lofts. Reserve `ruled: true` for intentionally flat-sided transitions.
4. **Check lettering from another angle.** Look for a raised edge or a groove as the camera moves. Keep flat stickers, logos and printed text in the reference frames. If the footage cannot establish depth, leave the lettering out of the printable solid unless the user explicitly requests embossing or engraving.
5. **Check and share in chat.** Run the part checks and compare renders from roughly the same front, side, and rear angles as the stills. Look at the outline, where parts meet, and where they touch the floor. Share the renders and editable files, along with any estimates or hidden details that remain unknown. Keep the original footage local.

The agent can extract stills with FFmpeg. These commands respect the video's rotation metadata.

```sh
ffmpeg -i walkaround.mov -vf 'fps=1,scale=200:-2,tile=6x3:padding=4:margin=4' sheet-%02d.jpg
ffmpeg -ss 4.25 -i walkaround.mov -frames:v 1 frame-04.25.jpg
```
