# Implementation and QA

## Contents

- Preflight
- Implementation discipline
- Accessibility
- SEO and sharing
- Validation stack
- Visual review
- Independent finish gate
- Repository handoff

## Preflight

Before editing:

- Read repository instructions and relevant skills completely.
- Inspect branch, status, ignored/generated paths, docs build commands, deployment config, and current runtime.
- Identify user changes and do not overwrite or bundle them accidentally.
- Determine whether the user requested research, diagnosis, implementation, publishing, or all of these.
- Create a task branch only when requested or repository practice requires it. Remember that uncommitted changes follow worktrees and are not isolated by a branch pointer.
- Preserve the incumbent design system during a refresh unless the brief explicitly calls for replacement.

## Implementation discipline

- Use the existing static-site generator or framework when it remains fit for purpose.
- Reuse tokens, layouts, search, code rendering, navigation, and deployment conventions.
- Keep public routes stable or add redirects.
- Treat generated output according to repository policy; do not commit it automatically.
- Keep source content and generated artifacts separate.
- Make capture scripts deterministic and configurable by arguments or scoped environment variables.
- Avoid adding dependencies when the platform or standard library is sufficient.
- Make claims and repeated product facts data-driven when practical.

For greenfield sites, choose the smallest maintainable stack that meets search, accessibility, versioning, and deployment needs. Do not introduce a client-heavy framework for a mostly static guide without a concrete reason.

## Accessibility

Verify at least:

- Semantic landmarks, logical headings, descriptive page titles, and one H1.
- Skip link and keyboard-reachable navigation/search.
- Visible focus and current-page state that does not rely on color alone.
- Text and meaningful non-text contrast; target WCAG AA for the supported conformance level.
- Alt text, captions, or transcripts matching each visual's function.
- Accessible names, states, errors, and instructions for controls.
- Reading order and reflow at narrow widths and zoom.
- Reduced-motion behavior and no essential information available only through motion.
- Touch target size and spacing appropriate to mobile use.

Calculate contrast against the actual surface beneath small text, placeholders, captions, and disabled states—not only the page background.

## SEO and sharing

Use verified metadata:

- Unique title and description.
- Canonical URL.
- Open Graph/Twitter image from the current product.
- Sitemap and robots behavior appropriate to the deployment.
- Structured data type and properties supported by the page and product.

Do not mark up ratings, reviews, price, platform, availability, or organization facts that are missing or inferred. Ensure preview image URLs resolve in production, not only locally.

## Validation stack

Run the narrowest relevant checks, then the full local stack:

1. Docs/source build.
2. Docs unit or construct tests.
3. Markdown/local-link and image validation.
4. Stale terminology and retired asset search.
5. Copy/claim checks and spelling if configured.
6. Product or frontend build when docs depend on current UI components.
7. Structured-data and generated metadata inspection.
8. Browser checks at representative desktop and mobile widths.
9. Visual inspection of key pages and assets.
10. Git whitespace and scoped-status review.

Use `audit_docs.py --fail-on-broken` as a portable baseline, not a replacement for the project's own build.

## Visual review

For each key page, inspect the full page and the first viewport. Check:

- Hierarchy: the reader sees product, outcome, proof, and action in the intended order.
- Line length and density: guides remain readable and marketing copy does not become a poster at phone width.
- Responsive behavior: no horizontal document overflow, clipped navigation, overlapping content, or tiny screenshots.
- Runtime: no broken images, console errors, failed requests, or missing fonts.
- Design integrity: no generic kicker above every heading, thick colored side tabs, decorative card grids without hierarchy, gradient text, or repetitive “AI” section patterns.
- Trust: limitations and recovery remain legible rather than buried in faint text.

Make one cohesive correction pass after findings; recapture only the pages affected.

## Independent finish gate

For a substantial redesign or full docs system, ask a fresh reviewer to inspect raw artifacts and captures. Provide the original request, artifact paths, project constraints, and verification results. Do not reveal the suspected answer or ask for praise.

Require a ship/no-ship verdict based on:

- Current-product accuracy.
- Position and proof clarity.
- Reader task success.
- Trust and claim integrity.
- Accessibility and responsive fit.
- Visual polish without templated patterns.
- Privacy and safe workflow capture.

Resolve all material no-ship findings and request a focused recheck.

## Repository handoff

Report:

- Branch and commit/staging state.
- Exact source pages, build files, scripts, and assets changed.
- Generated outputs intentionally omitted or included.
- Commands and outcomes for builds, tests, copy, link, responsive, and accessibility checks.
- Research links supporting the position.
- Known gaps, owner decisions, or unstable claims needing later revalidation.
- Unrelated pre-existing changes preserved.

Do not stage or commit unrelated files. Do not state that a branch is ready to merge if the relevant work remains uncommitted, unless the user explicitly wants a working-tree review first.