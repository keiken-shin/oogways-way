---
name: animating-brush-logos
description: Use when animating a logo or mascot - an intro, splash, loader, brush-stroke or draw-on reveal, idle blink, or a small interactive character. Also use when a logo animation feels mechanical, generic, lifeless, or too long, when it jumps at the end, or when it needs reduced-motion and dark-mode behavior.
---

# Animating Brush Logos

## Overview

The usual logo animation is a fade, a scale, or an even `stroke-dashoffset`. It moves the logo,
but it tells nothing.

**Core principle: the line is a performer. It draws, it becomes something, and then it is
alive.** The last frame must be the real logo, exactly.

## 1. Direct it before you code

Write a beat sheet. Each beat has one job:

| Beat | Job | Typical time |
|---|---|---|
| Question | Close to the paper. One stroke that could be anything | 1 to 2 s |
| Reveal | The camera steps back, and the same stroke becomes the character | 1 to 2 s |
| Rest | Nothing moves. The eye reads the shape | 0.3 to 0.8 s |
| Life | One small surprise: an eye opens, a tail flicks | 0.3 s |
| Handover | It lands in its real place in the interface, as the real logo | 0.5 to 1 s |

A splash can take about 5 seconds, and a click skips it. A loader is different: it is a short
loop that ends at once when the work is done. Never make the person wait for the animation.

When the owner draws notes on a frame, find what they want to *feel* and direct that. Do not
copy the arrows literally. Offer one idea they did not ask for.

## 2. Start from the player

Copy `assets/brush-stage.html` from this skill's folder. It is one file with no dependencies.
Replace the SVG inside it with the real one. Mark each path: `data-stroke` for a line the brush
draws, `data-mark` for a filled mark that appears after it, `data-mark="eye"` for one that opens and
blinks. Transforms on paths or groups are not supported: put them into the numbers first. The
player reads the shapes and the place from this SVG, so there is no second copy. Then change the
beats to fit *this* story. Open it in a browser. `?t=1.5` freezes it at that second, `?still` shows the end. It sends the event `logo-done` when it is
over, also after a skip. `data-theme="dark"` or `"light"` on `<html>` follows the setting of an app.

It is built on five rules. Keep them when you port it to another stack:

1. **The picture is a function of time.** `draw(t)` has no history, so any moment can be frozen,
   checked, skipped, or played again.
2. **A brush is not even.** The width changes with slow noise and gets thin at the ends. The
   noise is seeded: it is the same each time, or the ink swims.
3. **The hand redraws.** About seven times a second the line shifts by a hair. More looks nervous.
4. **Every mark uses the brush.** Eyes too. A perfect circle beside a brush line looks pasted on.
5. **It ends as the logo.** In the last beat the brush eases into the exact shape, and then the
   real SVG takes its place. A cross-fade instead makes the logo pale halfway.

## 3. Bring it to life

- **Idle:** slow breathing, and a blink every 3 to 6 seconds, sometimes two. Then leave it alone.
- **Reactions:** start with one (a wink when pointed at). For a mascot, add looking at the
  pointer, then a reward for a double click or a stroke. Show a hint once at most.
- **Poses:** give every pose the same parts in the same order (tail, back, ears, face, belly) and
  the same number of points on each. Then any pose flows into any other by mixing points.
- **Walking:** drive the legs by the distance moved, not by the clock, or the paws slide.
- **Over a painting:** fill the body with the paper color first, or the background shows through.
- **Scenes that can be cut:** when a click can interrupt a scene, run all moves on one clock and
  give each scene a number. A move of an old scene ends quietly.

## 4. Never leave out

- `prefers-reduced-motion`: show the finished logo at once. No idle motion.
- Light and dark: change ink and paper together, and check both.
- A canvas is decoration (`aria-hidden`). Anything clickable is a real button with a name, and it
  works with the keyboard.
- Stop drawing when the page is hidden. Scale the canvas for `devicePixelRatio`.
- When the script fails, the static logo is still there, because it is in the HTML.

## 5. Check it

Take screenshots at each beat **and halfway between beats**, in light, dark, and a small
window. Look at each one. Then prove the ending: compare the last frame *before* the
real logo takes over, such as `?t=4.69`, with `?still`. After the swap they are equal by definition.
A good poster frame at every beat is a good sign. A muddle halfway means the move is wrong.

You cannot see rhythm in screenshots. Ask the owner to play it, and say that you judged frames
and not motion.

## Common mistakes

- Everything moves at the same time, with the same easing.
- Strokes that mirror each other left and right. It looks like a machine.
- The logo jumps by a pixel at the end, because the animation used its own copy of the shape.
- Blinks on a fixed interval. The person starts to count.
