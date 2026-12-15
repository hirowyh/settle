# Notices

settle is under the Apache License 2.0, in `LICENSE` at the root of https://github.com/hirowyh/settle. It uses ideas and a few values from the projects below, under their licences.

- Emil Kowalski's skills, https://github.com/emilkowalski/skills: in `references/craft.md`, the gate, its purposes and the frequency rule, springs for anything interruptible, the release speed from a short history of samples, the flick threshold, the rubber band, ignoring extra fingers, hover gated to fine pointers, the bans on `scale(0)`, `transition: all` and `ease-in`, staggers of 30–80 ms, leaving the way it came, and reduced motion as fewer, gentler moves; the gesture maths in `references/motion.md` and `assets/kernel.js`; the Glass direction's material rules in `references/directions.md` (from apple-design), and the structure of the skill.
- taste-skill, https://github.com/Leonxlnx/taste-skill: most palettes and faces in `library/`, with surface steps added and greys and accents adjusted for contrast; `scripts/deal.mjs`, adapted from its `scripts/draw.mjs`; the model for `scripts/lint.mjs`; the three levels of a drawn picture in `references/directions.md`; and `scripts/photo.mjs`, adapted from its `scripts/assets.mjs`.
- ui-ux-pro-max, https://github.com/nextlevelbuilder/ui-ux-pro-max-skill: faces taken from its font pairings and its Google Fonts data, in `library/type.json`, and the format of the notes in `references/stacks/`.
- impeccable, https://github.com/pbakaus/impeccable, Apache License 2.0: ideas only, rewritten: the small-piece detectors in `scripts/lint.mjs` and `scripts/snap.mjs`, and the gotchas in `references/craft.md` on content hidden at rest, text covered by another element, a clipping container that cuts a tooltip, undersized text, low contrast and attention loops; no text or code is copied.
- Vercel's web interface guidelines, https://github.com/vercel-labs/web-interface-guidelines: the markup checks in `scripts/lint.mjs`, rewritten, and these rules in `references/craft.md`: honour reduced motion, animate transform and opacity, set the transform origin, keep animations interruptible, give autoplay over 5 s a pause, stop decorative loops under reduced motion, read no layout in the frame loop, offer tap and keyboard alternatives to gestures, and format dates with `Intl`.
- ibelick's skills, https://github.com/ibelick/skills, MIT License: ideas only, rewritten: loops that sleep off-screen in `assets/kernel.js` and `references/craft.md`, the drawn-device rule in `references/directions.md`, and the check of the finished file in `scripts/export.mjs`; no text or code is copied.
- Anthropic's frontend-design skill, https://github.com/anthropics/skills/tree/main/skills/frontend-design, Apache License 2.0: ideas only, rewritten: the subject choosing the look, one committed direction, the brief checked against the default answer (`SKILL.md`, step 3), and the list of where generated pages cluster in `references/tokens.md`; no text or code is copied.

Google Stitch's DESIGN.md format set the order of each direction's section in `references/directions.md`. Apple's iOS 27 and macOS 27 UI kits are the reference for the Glass and System directions, and settle ships none of their assets. Two design guides shaped rules in `references/craft.md` and `references/motion.md`: Apple's Human Interface Guidelines on motion, https://developer.apple.com/design/human-interface-guidelines/motion (motion with a purpose, less motion on frequent interactions, motion people can cancel, and no sustained oscillation near 0.2 Hz), and Google's Material Design motion, https://m3.material.io/styles/motion/overview/how-it-works (moves may overshoot while colour and opacity don't, and entering takes longer than leaving).

## Emil Kowalski's skills

```
MIT License

Copyright (c) 2026 Emil Kowalski

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## taste-skill

```
MIT License

Copyright (c) 2026 Leonxlnx

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## ui-ux-pro-max

```
MIT License

Copyright (c) 2024 Next Level Builder

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## Vercel's web interface guidelines

```
MIT License

Copyright (c) 2025 Vercel Labs

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
