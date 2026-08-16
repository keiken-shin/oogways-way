---
name: build-market-ready-docs
description: Research, create, or refresh market-ready product documentation that combines a conversion-focused website, trustworthy positioning, user task guides, developer reference, current screenshots or workflow demos, SEO metadata, and evidence-based quality assurance. Use for greenfield documentation sites, stale docs after product or UI changes, documentation redesigns, product-marketing pages attached to docs, README-to-docs expansion, new user/developer guide systems, competitive positioning research, or replacing deprecated product visuals and workflows.
---

# Build Market-Ready Docs

Turn product truth and current market evidence into a documentation site that helps a visitor decide, a user succeed, and a developer contribute. Support both greenfield creation and evidence-preserving refreshes.

Commands in this skill use `python` as the Python 3 launcher. Use `python3` on Unix-like systems or `py -3` on Windows when that is the launcher available in the host environment.

## Operating contract

- Use the host's available web-search or browsing capability for competitor, category, trust, standards, and platform claims. Prefer primary sources and cite every consequential market conclusion. If the host has no web capability, do not present current market conclusions as verified; stop at a source-needed research plan or ask the user to provide sources.
- Inspect the product, source, release notes, tests, routes, UI labels, and existing docs before writing. Treat shipped behavior as the source of truth.
- Preserve working information, URLs, brand cues, and build behavior during a refresh. Do not redesign by erasure.
- Distinguish verified fact, observed behavior, user hypothesis, and recommendation.
- Never invent adoption numbers, benchmarks, awards, testimonials, security guarantees, customer quotes, or compatibility claims.
- Show evidence before asking for trust. Name limitations when boundaries help a reader decide safely.
- Keep marketing, task guidance, explanation, reference, and contributor material distinct even when they share one site.
- Stop at a research brief when the user requests research only. Implement, capture assets, and verify when the user requests a build or refresh.
- Do not publish, deploy, merge, or mutate production systems without the required authority.

## Select the workstream

Choose one primary mode and record it in the brief:

| Mode | Start here | Preserve | Required proof |
|---|---|---|---|
| Greenfield | Product and audience discovery | Product language, brand assets, working app behavior | Current UI or runnable example |
| Refresh | Content, UI, route, and claim audit | Good pages, stable URLs, search equity, established visual system | Drift ledger from old claim to current truth |
| Marketing-only | Positioning and conversion path | Existing guide architecture | Product proof above feature inventory |
| Full docs system | Audience tasks and source architecture | Existing technical truth | User path, developer path, and maintenance model |

For a mixed request, use Refresh or Greenfield as the mode and treat marketing/full-docs as scope.

## Load the layers progressively

Read only the references required by the current phase:

1. Read [intake-and-audit.md](references/intake-and-audit.md) before inspecting a project or planning a refresh.
2. Read [market-research.md](references/market-research.md) before browsing, comparing competitors, or making positioning claims.
3. Read [positioning-and-copy.md](references/positioning-and-copy.md) before writing marketing or reader-facing prose.
4. Read [information-architecture.md](references/information-architecture.md) before adding pages, navigation, search, or page templates.
5. Read [visual-proof.md](references/visual-proof.md) before creating, replacing, or recording screenshots, GIFs, or video.
6. Read [implementation-and-qa.md](references/implementation-and-qa.md) before changing the docs site or declaring completion.
7. Read [deliverable-templates.md](references/deliverable-templates.md) when creating briefs, matrices, page briefs, or the final handoff.

## Core workflow

### 1. Frame the decision

Record the product type, primary audience, buyer/user relationship, docs scope, repository paths, current release state, brand constraints, desired action, and success signal. Identify whether a purchase, download, signup, API call, or internal adoption decision is at stake.

Make reasonable assumptions only when they do not change positioning or implementation scope. Surface consequential ambiguity before acting.

### 2. Build a product-truth ledger

Inspect the live or locally runnable product first, then corroborate with source and tests. Record:

- Current navigation, feature names, states, actions, safeguards, limitations, and platform support.
- What changed since the docs were last accurate.
- Which claims are directly observable, source-backed, release-backed, inferred, or unknown.
- Which screenshots, demos, metadata, links, and workflows are stale.

For an existing docs tree, run:

```bash
python scripts/audit_docs.py --root <project-root> --docs <docs-path>
```

Add repeated `--stale-term` flags for renamed views, retired workflows, old product names, or deprecated APIs. Use `--json` when another tool will consume the report.

Do not write final copy until every headline-level claim has an evidence source or is explicitly marked as a hypothesis.

### 3. Research the market and reader

Use current web research. Compare the product with direct competitors, substitutes, the status quo, and the reader's perceived risk. Research category conventions, trust failures, platform/store requirements, accessibility guidance, and documentation patterns only where they affect the decision.

Produce an evidence matrix with source URL, publication or access date, observed claim, audience, proof type, weakness or gap, and implication. Separate observation from inference.

### 4. Choose the position

Define one defensible market wedge. Complete this message spine:

- For **[specific audience]**
- who need **[high-value job]**
- **[product]** is **[category/frame]**
- that **[distinct outcome]**
- because **[observable mechanism or proof]**
- unlike **[status quo or alternative]**
- while explicitly **[trust boundary or tradeoff]**.

Convert the spine into a proof ladder: promise → mechanism → product evidence → review/safety evidence → limitation. Reject positions that depend on unsupported superiority, vague intelligence, fear, or a list of features.

### 5. Design the documentation system

Give every page one dominant reader job. Keep the marketing home a decision page, not a compressed manual. Organize task guides around outcomes, reference around lookup, explanation around concepts, and developer material around architecture and contribution.

Map every primary audience to an entry page, first success, next task, recovery path, and source/reference path. Preserve stable URLs during refreshes when practical; add redirects when changing them.

### 6. Write from proof outward

Draft page briefs before prose. Lead with the result a reader needs, use the product's real nouns, and place proof adjacent to claims. Prefer concrete examples containing the object's name, state, quantity, time, reason, or consequence.

Use sentence-case headings, active voice, descriptive links, short procedural steps, honest limitations, and clear recovery language. Keep internal implementation terms in developer pages unless a user must act on them.

### 7. Build current visual proof

Use real current UI whenever possible. Use deterministic synthetic data for reproducibility and privacy. Make one hero screenshot prove the product's differentiator, then make one short workflow prove the decision sequence. Do not turn the recording into a feature tour.

Capture before destructive confirmation unless the requested story specifically requires the result and uses safe disposable data. Replace stale social images and docs references; retain deprecated assets only when history requires them and make that status explicit.

### 8. Implement without breaking the site

Respect the existing framework, theme, URLs, build, analytics policy, and repository conventions. Add metadata, canonical links, sitemap/robots behavior, search records, and structured data only when the values are verified.

Keep the marketing surface more expressive than the guides. Reuse established tokens and components. Ensure screenshots have useful alt text and dimensions, navigation exposes a current state without relying on color alone, and all controls remain keyboard reachable.

### 9. Verify in layers

Run the project's build and tests, then validate:

1. Product accuracy and stale-term scans.
2. Local links, assets, headings, metadata, and search output.
3. Copy claims, CTA destinations, limitations, and terminology consistency.
4. Keyboard flow, focus, contrast, semantics, reduced motion, and responsive layout.
5. Desktop and mobile visual captures, including overflow, broken images, console errors, and readability.
6. Asset privacy, current UI, aspect ratio, file size, and workflow truth.
7. A fresh independent finish review when the change is substantial.

Do not call the work complete while a material accuracy, trust, accessibility, privacy, or current-product defect remains.

### 10. Hand off evidence

Report the position chosen, pages and assets changed, research sources, verification commands/results, unresolved assumptions, and branch or commit state. Distinguish pre-existing repository changes from skill-created changes. Never imply that uncommitted work is safely isolated by a branch.

## Required outputs

For full creation or refresh work, produce:

- A dated research and implementation brief.
- A product-truth or drift ledger.
- A sourced competitor/substitute matrix.
- A message spine and proof ladder.
- A page and navigation map.
- Marketing, user, and developer content in scope.
- Current product screenshots and a focused workflow demo when the product has a UI.
- Reproducible asset instructions or automation where practical.
- Build, content, accessibility, responsive, and visual QA evidence.
- A concise handoff with repository state.

Use [deliverable-templates.md](references/deliverable-templates.md) to keep these artifacts consistent.

## Deterministic helpers

Use the bundled scripts rather than rebuilding common scaffolding:

```bash
python scripts/init_research_brief.py --project "Product Name" --mode refresh --product-type "desktop app" --output docs-refresh-brief.md
python scripts/audit_docs.py --root . --docs docs --stale-term "Old View" --stale-term "Retired API"
```

Run `audit_docs.py --fail-on-broken` in CI or before handoff when local Markdown links and images should be complete.
