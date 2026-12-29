# A flow over time

States that play by themselves, one after another: most often a looping demo reel of an app's flow driven by a scripted cursor, which a person posts on X or puts in a landing page's hero; sometimes a screen nobody drives, such as a before-and-after of a redesign or an app working by itself, or a story in kinetic type and drawn objects. Requests sound like "a short looping animation that shows off my todo app" or "10 second promo animation for my habit tracker app, to post on twitter".

## Storyboard first

A reel is a story, and a wrong story wastes the whole build. Before building, show a storyboard and wait for a yes:

```
Booking a table, a dealt look, 1:1, 10 s loop
0.0  "Book a table" pill holds, framed large
1.0  cursor presses; the card grows out from behind the pill
2.5  taps 19:30; the indicator stretches to it
3.75 taps + twice; guests roll 2 → 4
5.0  presses "Book for 4 at 19:30"; the card folds back to a pill: Booking, then Booked
7.0  "Booked" has shown; the pill widens into the toast "Table for 4 at 19:30, Friday"; the camera edges closer
8.75 back to "Book a table" (frame 0)
Signature: the black pill is one object the whole way.
```

Times sit on the 0.25 s grid, and each line names its cause before its change. Name the look and the shape. One line says what the reel proves about the app.

## Anatomy

- **The shell**: `assets/reel.html`. Set `WORLD` (1080 × 1080 for square, 1920 × 1080 for 16:9), `DURATION` (8–14 s), the `CAMERA` keys and the `CURSOR` keys, and write the scene in `render(t)`. Each frame's styles depend only on `t`, so the scrubber and `window.reel.seek` can show any frame.
- **One object** that persists from the first frame to the last, the app's primary action. Containers grow out from behind it and fold back into it; it changes its label, never its identity.
- **The cause** of every change shows 0.3–0.4 s before it.
  - What a person does is led by the cursor: it is on the control by then, presses on the grid, and the pressed control dips with it. Aim it with `project(x, y, t)`.
  - What nobody on screen does is led by a mark that names it in the subject's own terms: a measurement line with its value for a layout fix, an outline sweeping the line being read, a short label for a sync. Its lines draw on in 0.15 s in `--accent`, its words in `--ink`, where nothing crosses them. Once the change lands it steps down to `--muted`, and 0.6 s later it clears over 0.2 s. A reel nobody drives takes the cursor out of the shell.
- **The camera** sizes each state to 60–80 % of the frame and edges closer, 1.2–3.3 % a second, while a state holds. Through a before-and-after it holds still, so the frame's edges are the ruler for every move.
- **Text** arrives by a mask rise, by typing behind a caret, or as rolling digits.
- **The before**, in a before-and-after, is the person's own screen when they have one, faults left in: their screenshot, or their code as it stands. An invented one is a plainer design that still passes every check, such as weaker hierarchy, tighter rows or generic labels, and never shows a default settle bans.
- **The loop**: the last frame equals the first. A story of a change holds its result, then returns in one quick move (`references/craft.md`, Fixed rules 10). Check `seek(0)` against `seek(DURATION - 0.01)`.

## Look

A dealt look by default (`scripts/deal.mjs`). Dark grounds (`--dark`) only when the app's subject happens in the dark (a cinema, sleep) or the person asks for it. When the app has a world of its own (a tea shop), the dealt look takes that world's colours (`references/tokens.md`).

## The signature moment

- The primary action growing into the whole flow and folding back, one object the whole way (Morph, Mask rise, Camera).
- A flood of colour from the pressed button turning one state into the next (Flood, Scene handoff, Camera).
- A number rolling to its total as the flow completes.

## Export

The live page is the deliverable. When the person wants a video, such as one for X, offer `scripts/export.mjs` (`SKILL.md`, Scripts).

## Pitfalls

From the reels a model built with no skill:

- An ending added on top of the flow, such as confetti. The flow's own result is the ending: the check, the toast, the ticket.
- Headlines that crossfade, and states that slide in from the side with a cut between them.
- A small interface in the middle of a large empty frame: frame each state.
- A change with no visible cause, so the reel reads as a slideshow.

## Recipes to start from

By the kind of change each part makes (`references/craft.md`, section 3), so a request nobody wrote a recipe for still finds its moves.

| The flow | Kind of change | Recipes in `references/motion.md` |
| --- | --- | --- |
| an app's states, one after another | changes screen | Morph, Mask rise, Camera |
| colour that carries one scene into the next | grows into something else | Flood, Scene handoff, Camera |
| words that arrive | appears | Typing, Letters on a beat, Mask rise |
| a picture that opens | grows into something else | Iris |
| a whole screen of labels that changes | swaps its content | Blur swap, as a cascade |
| a control showing its states | confirms | Check, Press, Morph, then the reel |
