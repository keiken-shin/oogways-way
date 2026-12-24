---
name: designing-story-logos
description: Use when creating, exploring, replacing, or critiquing a logo, app icon, favicon, or wordmark. Also use when logo ideas get rejected as too plain, soulless, generic, or too detailed, when a mark turns to mush at small sizes, or when choosing between logo directions.
---

# Designing Story Logos

## Overview

Left alone, agents make clean geometric app icons that any company could own. When told
"more soul", they swing to detailed illustrations that die at 32 px.

**Core principle: find the true story first, then cut it down to two or three shapes.**
Soul comes from the story and the hand. Clarity comes from the cutting.

## 1. Find the story

Look for what really happened: the first commits, the README, the owner's own words about why
they built it. Write it in one or two plain sentences, with a turn in it ("the others left,
this one stayed").

- No evidence of a story? Ask the owner one question: "What made you build this?" Do not invent one.
- The origin of the *name* is not a style brief. A word from some language does not mean the
  owner wants that culture's patterns. Use such a theme only when the owner asks for it.
- Ask which symbols are taken: the owner's other products, and the obvious rivals.

## 2. Turn it into pictures

Make at least six directions. Write this line for each one into a file before any drawing:

> **Name:** what you see. **Story:** which part of the true story it tells. **Weak side:** who
> else has one, or how it can be misread.

Drop a direction when the story line would also fit a random other product.

An image model is good for rough exploration. Its pictures are references for a pose or a
feeling. Always redraw the logo itself as a vector.

## 3. Cut

Redraw each survivor in a small square box, such as 32 x 32 units:

1. Keep the one thing that tells the story, and the one thing it stands on or acts on.
2. Delete everything else: background, texture, second character, small ornament.
3. Stop at two or three shapes. Holes such as an eye do not count. One continuous line is even better: it can be drawn as a
   signature, and it can be animated later.
4. It must work in one color. After that, one accent is allowed, on the part that matters most.
5. Put the hand back: slightly uneven curves, round ends, a shape that is not mirrored.
   Every part uses the same hand. A perfect circle beside a brush line looks like a mistake.

## 4. Look at it, large and small

```bash
python scripts/logo_sheet.py fox.svg kite.svg --out sheet.html
```

The path is relative to this skill's folder. It needs Python 3 only. It writes one page with
every mark from 256 down to 16 px, on light, on dark, and as an app tile. `currentColor` becomes
the ink. The heading and the text come from `<title>` and `<desc>` in the SVG, so put the story and
the weak side there. It also warns about
problems that a drawing hides: too many shapes, lines that get too thin, fonts, linked files.

Open the page, take a screenshot, and **look at it yourself** before the owner does. At each
size ask: "Would a stranger name the thing?" Warnings are hints. Your eyes decide.

**The small mark.** When the whole logo fails at 16 to 32 px, do not thicken it until it is
ugly. Try two ways: the same shapes without their details, and only the most telling part (the
eyes, the sail, the handle). Save the better one as `fox-small.svg` beside `fox.svg`, and the sheet
uses it up to 32 px. Ask the stranger question again: a
whale's tail alone reads as a sprout, so that part would be the wrong one.

## 5. Show it

Show three directions at most, with the sheet. For each: the story in one or two sentences, and
its weak side. Then name your pick and why. If a logo exists already, put it on the same sheet
and compare pros and cons honestly, including where the old one wins.
No file of the old logo? Ask for it, or mark your own redraw clearly as a guess.

| The owner says | Do this |
|---|---|
| "None work" | Stop. Ask what felt wrong, with your best guess. Do not send another blind batch |
| "Too plain", "no soul" | Go back to step 1. The story is missing, not decoration |
| "Too detailed" | Keep the stories they liked. Repeat step 3 on the same ones |
| "This one, but..." | Change only that. Keep the rest exactly |
| A better idea than yours | Test it on the sheet at real sizes, then say what you saw |

## 6. Finish

- One master SVG for the logo, one for the small mark. Generate all icon files from them with a
  script in the project, so nobody edits an exported PNG by hand.
- The wordmark: draw the letters with the same line as the logo, or use the product's own font.
  A new font only for the name makes a third style.
- Replace the logo everywhere: title bar, favicon, installer icons, README, about page. List the
  places you did not check.
- Say plainly that nobody has done a legal trademark check, unless a lawyer did. A web search is
  only a first look.

## Common mistakes

- Six variations of one idea shown as six ideas.
- Explaining a story that nobody can see in the picture.
- Judging only at 512 px on white.
- A closed eye drawn as a straight dash. It reads as a dash. A small curve reads as an eye.
