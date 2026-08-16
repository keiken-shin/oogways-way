#!/usr/bin/env python3
"""Create a structured market-ready documentation research brief."""

from __future__ import annotations

import argparse
import sys
from datetime import date
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Initialize a documentation research and implementation brief.")
    parser.add_argument("--project", required=True, help="Product or project name.")
    parser.add_argument("--mode", choices=("greenfield", "refresh"), required=True)
    parser.add_argument("--product-type", default="software product", help="Example: desktop app, SaaS, API, library.")
    parser.add_argument("--scope", default="marketing home, user guides, and developer docs")
    parser.add_argument("--output", help="Write to this path. Omit to print to stdout.")
    parser.add_argument("--force", action="store_true", help="Replace an existing output file.")
    return parser.parse_args()


def render(args: argparse.Namespace) -> str:
    mode_note = (
        "Inventory current pages, URLs, claims, UI labels, assets, and build behavior before changing them."
        if args.mode == "refresh"
        else "Derive the smallest complete docs system from audience journeys and current product truth."
    )
    return f"""# {args.project}: documentation research and implementation brief

Date: {date.today().isoformat()}
Mode: {args.mode}
Product type: {args.product_type}
Scope: {args.scope}

## Decision to improve

- Primary audience:
- High-value job:
- Desired action:
- Adoption risk or objection:
- Success signal:

## Operating note

{mode_note}

## Product truth

### Authoritative sources

- Runnable product:
- Source, route, API, or schema paths:
- Tests and fixtures:
- Release/version artifacts:

### Truth ledger

| Claim or behavior | Evidence | Type | Confidence | Allowed wording | Surfaces |
|---|---|---|---:|---|---|

### Drift or unknowns

| Existing claim/asset or open question | Current truth | Evidence needed | Required action |
|---|---|---|---|

## Market evidence

### Alternatives

| Alternative | Audience | Lead promise | Proof | CTA | Trust mechanism | Gap | Source + date |
|---|---|---|---|---|---|---|---|

### Category and trust findings

- Category convention:
- Reader language hypothesis:
- Material risk:
- Relevant standard, platform rule, or regulator source:

### Synthesis

- Observation:
- Inference:
- Documentation decision:

## Position

### Options considered

1. Position:
   - Evidence fit:
   - Competitive distinctness:
   - Trust tradeoff:
2. Position:
   - Evidence fit:
   - Competitive distinctness:
   - Trust tradeoff:

### Chosen message spine

For **[audience]** who need **[job]**, **{args.project}** is **[category]** that **[distinct outcome]** because **[mechanism/proof]**, unlike **[alternative]**, while **[boundary/tradeoff]**.

- Primary promise:
- Mechanism:
- Concrete example:
- Review/control proof:
- Recovery/boundary:
- Primary action:

## Documentation model

| Audience | Entry page | First success | Next task | Recovery | Reference/developer path |
|---|---|---|---|---|---|

### Route plan

| Current or proposed URL | Reader job | Keep/create/revise/split/redirect/retire | Destination | Reason |
|---|---|---|---|---|

## Page briefs

### Marketing home

- One-sentence answer:
- Objection order:
- Required proof:
- CTA:

### Getting started

- First successful task:
- Prerequisites:
- Expected result:
- Next links:

### Task/reference/developer pages

- Page:
- Reader job:
- Required evidence/example:

## Writing rules

- Product nouns:
- Voice:
- Claims requiring evidence:
- Prohibited language:
- Limitation/recovery language:

## Visual proof

| Asset | Reader question | Product state | Data source | Privacy/safety | Capture method |
|---|---|---|---|---|---|

### Workflow storyboard

| Beat | State | Reader should notice | Action | Hold/duration |
|---|---|---|---|---:|

## Search and sharing

- Titles and descriptions:
- Canonical/base URL:
- Social image:
- Sitemap/robots:
- Structured data and evidence:

## Implementation

- Branch/worktree state:
- Docs framework/build:
- Files and routes:
- Capture scripts:
- Generated output policy:

## Acceptance criteria

- [ ] Current-product terminology and behavior verified.
- [ ] Retired terms/assets absent except intentional history.
- [ ] Marketing claim and proof align.
- [ ] User and developer paths complete.
- [ ] Build and docs tests pass.
- [ ] Local links and assets resolve.
- [ ] Accessibility and keyboard checks pass.
- [ ] Desktop/mobile visual checks pass without overflow.
- [ ] Assets contain no sensitive data and show the current workflow.
- [ ] Scoped repository state and unresolved decisions reported.
"""


def main() -> int:
    args = parse_args()
    content = render(args)
    if not args.output:
        sys.stdout.write(content)
        return 0

    output = Path(args.output)
    if output.exists() and not args.force:
        print(f"init_research_brief.py: output exists (use --force): {output}", file=sys.stderr)
        return 2
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(content, encoding="utf-8")
    print(f"Created {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())