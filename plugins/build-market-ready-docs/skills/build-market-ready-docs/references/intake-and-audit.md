# Intake and audit

## Contents

- Intake record
- Greenfield discovery
- Refresh audit
- Product-truth ledger
- Drift ledger
- Existing-docs inventory
- Exit gate

## Intake record

Capture only decisions that affect the work:

| Field | Questions |
|---|---|
| Product | What exists today? What version or branch is authoritative? |
| Audience | Who decides, who uses, and who develops or integrates? |
| Job | What high-value outcome brings each audience to the docs? |
| Desired action | Download, trial, signup, purchase, first task, API call, contribution? |
| Scope | Marketing home, user guides, reference, developer docs, assets, build system? |
| Constraints | Brand, framework, routes, legal/security wording, offline/privacy promises? |
| Success | What observable reader or build outcome defines completion? |
| Repository state | Branch, dirty files, generated output, existing work to preserve? |

Do not block on preferences that can be discovered from the product or repository. Ask only when an answer materially changes positioning, authority, or architecture.

## Greenfield discovery

Inspect in this order:

1. Runnable product or deployed experience.
2. Source routes, UI labels, schemas, public API, commands, and configuration.
3. Tests and fixtures that show intended behavior and edge cases.
4. Release notes, issues, roadmap artifacts, store listings, and README.
5. Existing brand assets and product screenshots.

Identify the smallest complete docs system that supports the reader journey. Do not begin with a generic page list.

## Refresh audit

Preserve before replacing. Inventory:

- Page URL, title, audience, job, freshness, inbound importance, owner, and action.
- Navigation labels, search coverage, metadata, structured data, and social previews.
- Current screenshots, captions, recordings, diagrams, code samples, and download links.
- Repeated terminology and claims shared across README, store copy, site, app, and release docs.
- Build scripts, generated directories, templates, redirects, link checking, and deployment rules.

Run the bundled audit and then inspect the highest-risk pages manually:

```bash
python scripts/audit_docs.py --root . --docs docs --stale-term "OldName"
```

The script finds structural issues; it cannot decide whether prose is strategically correct.

## Product-truth ledger

Use one row per consequential statement:

| Claim or behavior | Current evidence | Evidence type | Confidence | Reader impact | Allowed wording |
|---|---|---|---:|---|---|
| Example: actions require review | UI review dialog + integration test | Observable + tested | High | Trust | “Review the exact set before confirming.” |

Evidence types:

- **Observable:** visible in the current runnable product.
- **Tested:** enforced by automated tests.
- **Source-backed:** clearly implemented but not directly demonstrated.
- **Release-backed:** stated in an authoritative release artifact.
- **Inferred:** plausible interpretation; do not turn into an unqualified claim.
- **Unknown:** requires product-owner input or omission.

Require Observable, Tested, Source-backed, or Release-backed evidence for headline, safety, compatibility, privacy, and performance claims.

## Drift ledger

For refreshes, record changes explicitly:

| Existing claim/asset | Current truth | Evidence | Required change | Surfaces affected |
|---|---|---|---|---|
| Retired workspace name | New staged decision view | Current UI + route registry | Rewrite guide, screenshot, demo, metadata | Home, guide, README, social image |

Search all user-facing surfaces, not only the primary docs directory. Include code comments only when they generate or explain public docs.

## Existing-docs inventory

Classify each page:

- **Keep:** accurate, useful, and correctly placed.
- **Revise:** right reader job, stale wording or evidence.
- **Split:** mixed marketing/task/reference jobs.
- **Merge:** duplicative or too thin to justify navigation.
- **Redirect:** valuable URL whose content moves.
- **Retire:** no continuing reader need; preserve history only if required.

Avoid deleting a page because its design looks old. Evaluate traffic or inbound importance when data is available, and preserve working anchors or redirects.

## Exit gate

Proceed to market research only after:

- The current release and authoritative source paths are known.
- Main audiences and desired actions are explicit.
- Headline-level product claims have evidence states.
- Stale workflows, labels, assets, and URLs are listed.
- Existing changes in the worktree are separated from the docs task.