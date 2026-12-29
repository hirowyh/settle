---
name: settle
description: Builds one finished piece of interface that moves well from a plain description, in a look dealt fresh for each request. It makes a control such as a switch or a slider, an animated chart, a widget or card, a screen or page inside someone's app, or a short looping animation that demos an app, and it adds motion to a piece the person already has. Use it whenever someone wants such a piece to look and feel good, even in a beginner's loose words like "make it pop" or "feels nice to click", and even when they never mention motion. Whole websites and landing pages belong to page-design skills, and settle builds only the moving piece inside one; video editing and title sequences belong to video tools, and reviews of existing animation code to animation-review skills.
---

# settle

Turn a request like "a switch that feels really nice to click" or "a short looping animation that shows off my todo app" into a live piece with motion that settles the way physical things do. The motion craft is the same on every piece; the look is dealt fresh for each request, or inherited from the person's project.

Paths below are relative to this file's folder. Run every script from the working folder (the project's root, or the folder the piece goes in) by its full path, `node <this folder>/scripts/deal.mjs …`: the scripts write their files where you run them.

## How a request runs

1. **Read the context.** Find out whether you are in a project: a `package.json` that names a framework, or a folder of HTML pages. In a project, note how it writes styles, the look its tokens or theme set, any design record it keeps (a `DESIGN.md`), and any motion library it already uses. Then read the request: which structure in `references/kinds/` it is, whether it is a showcase or part of a product (`references/craft.md`, section 1, sets how much each moves), and what its beginner's words ask for, which `references/words.md` translates.
2. **Deal or inherit the look.**
   - A project with a look of its own keeps it: map that look onto the sheet's variables, and deal only what it lacks with `--keep palette,type`.
   - Otherwise deal: `node scripts/deal.mjs --brief "<the request in one line>" --kind <control, data-view, composite or flow>`, with the flags `references/words.md` gives for the request's words, and `--project` when you are in a project, so later pieces there inherit the look. Build look 1, the dealt look: `--pick 1`. Take look 2 or 3 only when look 1 clashes with the subject, and name the clash: `--pick 2 --because "an icy grey ground for a breakfast menu"`. `references/tokens.md` has the rules.
   - A dealt look has a direction, which dresses the piece; the request sets its form. Read its section in `references/directions.md`, and Every direction at the top, before the brief.
3. **Write the brief, or a storyboard.**
   - For a control, a data view or a composite, state the brief in two lines and build straight away: what it is, what the direction becomes for this subject, the look, the signature moment, and the defaults you chose. "A Pomodoro timer for a study site. Instrument: the timer is a kitchen timer's face, minute ticks round a bezel; look 1, putty and black; signature: the Start button becomes the bar that drains; 25 minutes, 5-minute breaks."
   - For a flow over time, or a request that could mean two very different things, show a storyboard (`references/kinds/flow.md` has the format) and wait for a yes.
   - Before building, picture what any similar request would get. Change each part of the brief that matches that picture.
4. **Build it where the piece goes.**
   - **No project:** one HTML file built on `assets/page.html`, or `assets/reel.html` for a reel. It holds the sheet, the direction's page rules, the kernel (`assets/kernel.js`) pasted whole into the head's module script, and the recipes from `references/motion.md` that the piece needs.
   - **A project:** a component in the project's framework and styling, the kernel copied in once as a module, the sheet in the project's global stylesheet. `references/stacks/` has one note per stack.
   - **Motion for a piece that already exists:** keep its markup and its look, and give each of its changes the move the grammar names (`references/craft.md`, section 3), through the gate. What its look, keys, focus or targets get wrong goes in the hand-over as an offer.
   - The structure's file in `references/kinds/` says which recipes to start from, by the kind of change each part makes.
5. **Check it.** As `references/review.md` describes: lint a standalone file, and shoot frames with snap.mjs, on the file or on the project's dev server. Fix what reads wrong in the contact sheet and shoot again, three rounds at most; a fault still left is named in the hand-over. A check that misbehaves, such as a drag snap cannot land or a server that will not start, gets two tries; then hand over with it named as unchecked.
6. **Hand it over** (below).

## What to read

| File                                                                            | Read when                                                                                                         |
| ------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| `references/craft.md`                                                           | Every build: the rules every move follows, the banned list and the gotchas                                        |
| `references/tokens.md`                                                          | Every build: how a look is dealt or inherited, and how it is used                                                 |
| `references/directions.md`                                                      | Every build with a dealt look: its direction's section                                                        |
| `references/motion.md`                                                          | Every build: the sheet and the base page; then only the recipes the structure's file in `references/kinds/` names |
| `references/kinds/control.md`, `data-view.md`, `composite.md`, `flow.md`        | The piece's structure: its anatomy and the recipes to start from                                                  |
| `references/stacks/html.md`, `react-next.md`, `vue.md`, `svelte.md`, `astro.md` | Where the piece goes: `html.md` for a standalone file, the project's stack otherwise                              |
| `references/words.md`                                                           | The request describes a feeling, such as "make it pop"                                                            |
| `references/review.md`                                                          | The check step                                                                                                    |

## Hard rules

- **The piece goes where the person works.** In a project: the project's framework and styling, no new package, and the project's own motion library when it has one, carrying settle's timing. With no project: one self-contained HTML file with the kernel pasted in, whose only outside request is the look's one font link; it must still hold in the system font. A photo fetched on request sits beside it.
- **The request sets the form.** A control stays at its real size, a widget stays one card or panel, and a full screen comes only when the request asks for a screen. A request for a whole landing page or website gets only the moving piece in it, such as the app's slideshow, built to drop into the page, and the hand-over leaves the page to a page-design skill. The ground around the piece stays plain.
- **The look comes from the sheet and the direction.** Every visual value comes from the sheet's variables or tints of them, with one ground, one ink and one or two accents. The dealt direction dresses the piece, and a dark ground is for a subject that happens in the dark.
- **Motion from the kernel.** Every move that answers a person, and every state change, runs on `settle.track`, `settle.stretch` or `settle.move` with a preset from the look's register, `settle.register()`.
- **Time from `settle.now()`.** Handlers set targets; one `requestAnimationFrame` loop draws every moving style from the current time. snap.mjs stops that clock to check frames.
- **The craft holds on every piece.** Every piece follows the fixed rules in `references/craft.md`, section 4, and nothing on its banned list appears unless the request names it. The lint flags the banned list.
- **Cost counts.** Every tool call spends the person's usage. Build once, keep to step 5's limits on checking, and leave the scripts themselves undebugged: the hand-over names what went unchecked.

## Where the file goes

With no project, write it in the working folder under a short name from its subject, such as `tea-timer.html`, unless the person names a path. In a project, put it where the stack note says, named in the project's own style, and show it somewhere the person can open: a page or route of its own when the request names none. Keep the piece's tunable numbers together at the top of its script: the data, and any timing the register does not set.

## Hand-over

Reply with:

- Where the piece is, how to open it (the file, or the route and the command that starts the dev server), and one line on what it is and its signature moment.
- Two or three things to try: "drag the knob past the end", "press Tab, then the arrow keys".
- Two knobs to tweak, named as they appear at the top of the script.
- Where their photo goes, when a drawing stands in for one: the element to swap for an `<img>` of theirs.
- For a piece they already had, the fixes you would make, one line each and five at most: what breaks a rule that holds in every look, such as more than one headline figure, text under its contrast, coloured words, small tracked capitals, em dashes joining copy or a control no key reaches. Make them only when the person says yes.
- What went unchecked, if anything, such as Safari on a real phone.
- An offer to re-deal one part of the look (`node scripts/deal.mjs --redeal palette`), and for a vague request three variants behind a switcher.

For a reel, offer the video export, `node scripts/export.mjs reel.html --out reel.mp4` (Scripts, below).

## Scripts

| Script                                                                                            | Does                                                                                                                                                                                                                                          |
| ------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `scripts/deal.mjs --brief "…" [--kind …] [--tone …] [--direction …] [--register …] [--dark] [--have photos] [--keep …] [--project]`                     | Deals three looks; `--pick <n>` prints the chosen sheet (and keeps it as the project's look with `--project`); `--redeal <part>` deals one part again; `--check` checks the library                                                           |
| `scripts/lint.mjs <file>`                                                                         | Static checks of a standalone file; exits 1 on a FAIL                                                                                                                                                                                         |
| `scripts/snap.mjs <file or url> --out <dir> --sheet [--size WxH] [--times …] [--do "…"] [--calm]` | Frames on a stopped clock with real input and a contact sheet, then the checks of the settled page that its header lists                                                                                                                      |
| `scripts/export.mjs <reel> [--out reel.mp4] [--gif] [--once] [--samples 4]`                       | A reel to MP4 at 60 fps in its own shape, from one lossless render through ffmpeg, then a check of the MP4's frames; `--gif` adds a GIF beside it, `--once` plays that GIF once, `--samples 4` adds motion blur at four times the render time |
| `scripts/photo.mjs "<what it shows>" [--out photo.jpg]`                                           | One openly licensed photo (CC0, public domain or CC BY) saved where it runs, with the credit line for the piece; only when the person asks for a real photo                                                                                   |

They need Node 22 or later and a Chromium browser: snap.mjs finds Chrome, Chromium, Edge or Brave in its usual place, and any other through `CHROME`. When none is found, it says so in one line: review the code against `references/review.md` and name the frames as unchecked. Export also needs ffmpeg, and photo.mjs a network. Nothing to install.

## With no shell

Where scripts cannot run, as in a chat with no shell: read `library/directions.json`, `library/palettes.json` and `library/type.json`, keep the entries whose kinds and tones fit the request, and take the entry at the position given by the request's length in characters, counted around each list, so different requests land on different looks. Build from the same files, review the code against the rubric in `references/review.md`, and say in the hand-over that the frames went unchecked.

## Credits

`NOTICE.md` names what settle takes from each project it draws on, and holds their licence texts.
