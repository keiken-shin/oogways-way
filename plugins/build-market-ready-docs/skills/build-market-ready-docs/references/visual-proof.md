# Visual proof

## Contents

- Purpose
- Asset plan
- Screenshot direction
- Workflow recording
- Deterministic capture
- Privacy and safety
- Deprecation
- Acceptance checks

## Purpose

Treat product visuals as evidence, not decoration. Each asset must answer a reader question:

| Asset | Reader question |
|---|---|
| Hero screen | Is this a real product, and does it visibly support the promise? |
| Detail crop or full screen | Where is the mechanism or proof? |
| Workflow demo | How does evidence become a reviewed result? |
| Diagram | How do components, data, or responsibility connect? |
| Social preview | What single product truth survives outside the site? |

Do not create a visual merely to fill empty space.

## Asset plan

Inventory each existing asset:

| Path | Surface | Product version | Claim proved | Contains sensitive data | Action |
|---|---|---|---|---|---|

Choose Keep, Recapture, Replace, Retire, or Historical. A screenshot becomes stale when labels, layout, workflow, data meaning, or safety behavior change—not only when colors change.

## Screenshot direction

Prefer a current, readable product state:

- Show the differentiating object or decision, not an empty dashboard.
- Use realistic synthetic data with coherent names, dates, quantities, and states.
- Keep critical labels readable at rendered size.
- Capture complete app chrome when orientation matters; crop only when the surrounding context is unnecessary.
- Preserve aspect ratio and use one consistent device/window scale.
- Use the same theme and platform treatment the reader will encounter.
- Avoid giant perspective mockups, glare, depth effects, or tiny screens that hide evidence.
- Write alt text that conveys the proof, not “product screenshot.”

For a first viewport, balance promise and product evidence. The screen should not force the headline into an unreadable column.

## Workflow recording

Tell one story with three to six beats. A strong sequence is:

1. Starting context or result.
2. Evidence or object selected.
3. Intent staged/configured.
4. Scope reviewed.
5. Outcome or recovery path.

Record the workflow that supports the position, not a tour of every navigation item. Hold evidence frames long enough to read. Keep pointer movement direct and avoid repeated menu travel.

Stop before destructive confirmation when the story is about review and safety. Show completion only with disposable data and when the result itself is necessary proof.

For GIFs, optimize dimensions, palette, frame holds, and file size. For longer motion or text-heavy UI, prefer MP4/WebM with captions and a poster image. Respect reduced-motion preferences; never make an essential explanation motion-only.

## Deterministic capture

Automate capture when the project can run locally:

- Fix viewport, device scale, theme, locale, clock, seed, and mock dataset.
- Wait for a stable product state, fonts, and network idle conditions.
- Select elements by roles, labels, stable test IDs, or durable semantics—not brittle generated classes.
- Write temporary frames outside tracked assets.
- Produce the final still and sequence from the same authoritative run.
- Document commands and environment variables.
- Fail when expected labels or states are missing rather than capturing the wrong view.

Use a mock backend only when it accurately models the current product and avoids personal or production data. Mark mock-only behavior and corroborate it with source/tests.

## Privacy and safety

Before saving any asset, inspect visible:

- Usernames, home directories, email addresses, account names, tokens, IDs, hostnames, customer data, and proprietary filenames.
- Browser tabs, notifications, recent files, bookmarks, desktop wallpaper, or system tray.
- Destructive actions, real billing, external messages, or production mutations.

Use synthetic or disposable data. Blur is a last resort because the original sensitive pixels still existed in the workflow and may survive derivative files or history.

## Deprecation

When replacing assets:

1. Search Markdown, HTML, CSS, metadata, manifests, store copy, README, and build scripts for the old filename and workflow terms.
2. Update captions, alt text, social images, and structured data.
3. Remove the asset only when no historical or release artifact needs it and deletion is authorized.
4. Otherwise move or label it as historical and ensure current navigation does not surface it.
5. Update the capture instructions so the next maintainer cannot accidentally recreate the retired story.

## Acceptance checks

Verify each asset at its real rendered size:

- Current product labels and workflow.
- Claim is obvious without relying on the caption.
- No clipped chrome, stretched ratio, broken fonts, or unreadable measured data.
- No personal or production information.
- Appropriate alt text or transcript.
- File size and format fit the delivery surface.
- Mobile layout does not make the evidence illegible.
- Social preview has safe cropping.
- Demo reaches the promised review or result state and does not imply automation the product lacks.