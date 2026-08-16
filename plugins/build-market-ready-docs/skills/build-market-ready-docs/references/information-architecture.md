# Information architecture

## Contents

- Reader modes
- Site model
- Greenfield map
- Refresh map
- Page contracts
- Navigation and search
- Metadata and lifecycle

## Reader modes

Treat these as different needs even if the site uses fewer visible sections:

| Mode | Reader need | Best content |
|---|---|---|
| Decide | Is this relevant and trustworthy? | Marketing home, comparison, pricing, security/privacy |
| Learn | Help me build a mental model | Tutorial or guided first success |
| Do | Help me complete a goal | Task guide or how-to |
| Look up | Give me an exact fact | Reference, API, command, config, compatibility |
| Understand | Explain why or how it works | Concept, architecture, safety model |
| Contribute | Help me change or release it | Developer setup, contribution, release docs |

Do not combine all modes into a single long page because navigation seems inconvenient.

## Site model

A compact product docs system commonly needs:

- **Home:** decision and primary action.
- **Getting started:** shortest verified route to first value.
- **Task guides:** high-frequency or high-risk outcomes.
- **Workspace/product reference:** stable UI, commands, configuration, schemas, or API.
- **Safety/privacy/security:** evidence and boundaries proportional to risk.
- **Developer:** architecture, build, contribution, release, and integration.
- **Changelog/migrations:** only when version drift affects users or developers.

Use the smallest set that covers real reader jobs. Page count is not a quality metric.

## Greenfield map

Build from journeys:

| Audience | Entry | First success | Next task | Failure/recovery | Deep reference |
|---|---|---|---|---|---|

Then create pages. Do not start from a competitor sitemap.

Define ownership and source of truth for claims that appear on several surfaces. For example, keep supported platforms in one data/config source when the build can reuse it.

## Refresh map

Create a route ledger:

| Current URL | Reader job | Action | New URL | Redirect | Reason |
|---|---|---|---|---|---|

Preserve URLs and anchors that still serve the same job. If navigation labels change while the route remains, update search terms and internal links. If content moves, add redirects and preserve inbound intent.

Split a page when marketing and procedural copy compete. Merge pages only when they serve the same audience, intent, and lifecycle.

## Page contracts

### Decision page

Must answer in the first useful viewport:

- What is it?
- Who is it for?
- What distinct outcome does it create?
- Why is it credible or safe to try?
- What should the reader do next?

### Getting started

State prerequisites, install/setup, first successful task, expected result, and next links. Avoid explaining the entire architecture.

### Task guide

Use: purpose → prerequisites/consequences → steps → result → recovery/limits → related reference.

### Reference

Optimize for scan and lookup. Use stable headings, exact labels, tables, parameter/field definitions, defaults, constraints, examples, and version notes.

### Explanation

Connect concepts, tradeoffs, data flow, trust model, and rationale. Do not disguise steps as conceptual prose.

### Developer entry

Offer a verified quickstart, architecture map, repository conventions, test commands, and contribution/release routes.

## Navigation and search

Provide more than one way to reach important pages when the site is larger than a few pages:

- Global navigation for audiences or content families.
- Local navigation for sibling pages.
- Page contents for long documents.
- Search with titles, headings, aliases, and current product terms.
- Contextual next-step links.

Mark the current page semantically and visually without relying on color alone. Keep mobile navigation keyboard and screen-reader usable. Use labels readers recognize; avoid internal organization names in public navigation.

## Metadata and lifecycle

Give each public page:

- Unique, descriptive title and description.
- Canonical URL.
- Current social preview where sharing matters.
- Searchable page text and useful heading hierarchy.
- Last-updated or version context when staleness has consequences.

Use structured data only when the page and product satisfy the type and every property is verified. Generate sitemap and robots behavior consistently with the deployment target.

Define maintenance triggers:

- UI label or route change.
- Product behavior, platform, plan, pricing, permission, or data-path change.
- New release or migration.
- Screenshot-visible design change.
- Broken link, stale example, support trend, or search failure.

Attach docs review to these changes rather than relying on occasional rewrites.