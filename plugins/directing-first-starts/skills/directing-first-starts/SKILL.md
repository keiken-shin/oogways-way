---
name: directing-first-starts
description: Use when designing or building the first launch of an app - onboarding, a setup wizard, welcome screens, or a first-run intro. Also use when an app drops new users straight onto an empty main screen, when setup feels like a form, when a required program or download is missing on first run, or when a first impression should be cinematic.
---

# Directing First Starts

## Overview

A first start fails in one of two ways: a pretty tour that sets nothing up, or a form that
nobody remembers.

**Core principle: one short film in which every step really sets something up.** The person ends
in a working app, and the last picture of the film is the first picture of the app.

## 1. Decide what the person must leave with

List what the app needs before its first real use, and what makes it theirs. Three to five pages
are enough, and the opening does not count. Each page asks **one** question and changes something real.

| Page | Typical job | Rule |
|---|---|---|
| Hello | A name, and what the app promises | One plain sentence, true today |
| Look | Light or dark, a color | The film itself changes at once |
| The hard part | A missing program, a key, a model, an account | See section 3 |
| Help | Two or three choices with a cost, off or on | Say the cost: size, time, what is stored |
| Begin | Nothing to fill in | Hands over to the app |

Leave out feature tours, and anything that has a good default and a place in Settings.

## 2. Direct it

- **One idea carries all pages.** A traveller, a painting that grows, a room that fills. Each
  page adds a piece, so progress is a picture and not only dots.
- **An opening that asks for nothing.** A few seconds: a question, a reveal, one surprise. Then
  page 1 is already there.
- **Movement joins the pages.** The camera travels to the next page. Pages do not blink in and out,
  and old words are gone before new words cross their place.
- **One thing to play with,** such as a mascot that follows the pointer. It never covers a
  control, and one hint is enough.
- **Compose for the words.** Art sits around the text, with calm paper behind it. Prefer wide,
  uneven, horizontal strokes over symmetrical ones that stand at both sides like curtains.
- **The end is a handover.** The logo or mascot goes to its real place in the app, measured at
  that moment, and the app is behind it.

**Show a sample first.** Build one HTML file that plays, with buttons that change only the
sample, and a small control strip outside the picture to choose each state of section 3 and a new
or existing person. Offer at most two looks. Build it into the app after the owner says yes. Taste changes
are cheap in the sample and slow in the app.

If a logo changes later, update the sample and every ending that uses it before you build.

## 3. The hard part must repair itself

This page decides if the app works. The missing thing can be a program, a model, a file or an
account: leave out the states that cannot happen. Write down every state before you code it, and give each one
a title, one sentence, and one action:

1. Everything is here: pick the best choice for this computer, and say why.
2. Something else that also works is here: offer it before you ask for an install.
3. The program is missing: open the official page, and keep looking. **Notice by yourself** when
   it runs. No "Check again" button as the only way on.
4. The program is here but empty: get what is needed with one click. Show size and progress, and
   let the person stop it.
5. A download is on the way: let the person go on. The last page says what still comes.
6. It failed: no internet, a full disk, a damaged file. Say it in plain words, and what to do now.
   Keep the part that arrived, and go on by itself when the internet is back.

A large download starts only with its own press, never with Enter that means "next".
Never send a person to a terminal. Never open the app as if it works when it does not.

## 4. The contract

- [ ] **Skip is always there,** first "Skip intro", then "Skip setup". Back works, and keeps the answers.
- [ ] **Each choice is saved when it is made,** in the same setting that the Settings page uses.
- [ ] **Only new people see it.** An update must not show it to someone who has data. Decide by
      a stored flag, and by existing data for versions from before the flag.
- [ ] **It can be played again** from Settings. Playing it again changes nothing by itself.
- [ ] **Nothing here can lock someone out.** Art missing: the pages work without it. Film broken: the app opens.
- [ ] **Closing halfway is fine.** Next time it goes on at the same page, without the opening, and
      answers that were saved do not make this person look like an existing one.
- [ ] **Keyboard and screen reader:** a named dialog, focus on the new page, Enter goes on, art hidden.
      Focus fails without a word on something still hidden by its transition: check where it went.
      App shortcuts wait until it is closed.
- [ ] **Less motion:** no opening, no camera, the finished pictures.
- [ ] **The window still works:** it can be moved, made small, and closed. Test the smallest size.
- [ ] **Nothing is asked twice.** The app does not ask again for what was answered here.

## 5. Test it as a new person

Use an **empty data folder**, never your own data. Play it to the end like a person, with real
clicks and keys. Then test each state of section 3. Use small stand-in servers for missing
programs and downloads, so nothing large is really downloaded, and say so in the report.

Also test: skip in the middle of the opening, fast clicks on Next, Back, a resize during a move,
light and dark, reduced motion, closing the app halfway, an existing user, and playing it again.
Look at screenshots of every page, at the middle of the moves too.

## Common mistakes

- Beautiful pages with buttons that save nothing.
- The person waits for the film. A quick person must reach the app in seconds.
- A promise on page 1 that the app breaks on page 3, such as "all stays here" beside a cloud login.
- Several megabytes of art. Use a few transparent pictures in a modern format, and draw the rest.
- The mascot stands on the Next button.
