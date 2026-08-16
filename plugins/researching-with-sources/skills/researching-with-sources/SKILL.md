---
name: researching-with-sources
description: Use when researching a topic on the internet where the answer has to be trustworthy - academic citations and effect sizes, market sizing and competitor analysis, technical or purchasing decisions, or practical how-does-it-work questions. Also use when search results are dominated by vendor listicles, SEO glossary pages, comparison posts written by the thing being compared, or blogs that contradict each other, and when a number needs tracing back to a primary source.
---

# Researching With Sources

## Overview

Research fails at weighting, not at finding. Baseline testing showed agents reliably locate
excellent primary sources — then hand a vendor blog and a national-lab study the same rhetorical
weight, and quarantine the caveat in a closing section nobody reads.

**Core principle: a claim inherits the tier of its weakest load-bearing source, and that tier
travels with the claim — in the sentence, not in a footer.**

## Source tiers

| Tier | What it is |
|---|---|
| **A — Primary** | The study, dataset, spec, filing, standard, or official record itself |
| **B — Independent** | Peer review, national lab, `.gov`/`.edu`, press or org with no stake in the answer |
| **C — Interested** | Published by someone who profits if you believe it: vendors, advocacy groups, consultancies selling the remedy |
| **D — Unvetted** | Blogs, listicles, forum posts, SEO glossary pages, AI-generated summaries |

**The interest test — one question: *who profits if I believe this?*** If the answer is "whoever
published it," it is tier C however rigorous it looks. A vendor benchmark the vendor wins is
tier C. So is a market-size figure from a firm selling market reports, and a statistic from a
company whose product that statistic justifies.

C and D are usable. They are not evidence *for* a claim — they are evidence the claim is
**being made**, which is a different and often useful fact.

**The tiers are your grading tool, not output vocabulary.** Never write "tier A" or "tier C" in
the report. Say what makes the source what it is — "national-lab field measurement", "published
by a firm that sells the report" — so a reader who has never seen this skill understands the
weight without a legend.

## The output contract

Produce these four parts, in this order.

1. **The answer**, stated directly, in the strength the evidence actually supports.
2. **The claims.** Where a number is load-bearing, name its source in the same sentence, and name
   the interest if there is one — "Faros AI, which sells engineering analytics, reports +441%."
   Match the verb to the tier: tier A *found* or *measured*; tier C *claims* or *reports*; tier D
   *one blog post asserts*.
3. **What you could not reach.** Paywalls, 403s, PDFs that would not extract, sources found but
   not read, figures you took from an abstract rather than the paper. A source that silently
   vanishes because it was inaccessible is the failure mode with no symptom — the reader cannot
   tell the difference between "not relevant" and "I could not open it."
4. **Sources**, linked.

## Mode traps

| Mode | The trap | What it costs you |
|---|---|---|
| **Citation** | Secondary sources misquote effect sizes and misattribute them | Read the primary. If you only saw the abstract, say so per contract §3 |
| **Market** | Vendors size their own market; comparison posts are written by a competitor | Separate the broad category from the specific slice; check a top-down figure against a bottom-up estimate |
| **Practical** | Manufacturer and contractor pages contradict each other and the physics | Prefer measured field data over spec sheets; sanity-check against the physical limit or an independent test |

## When to stop

Stop at **saturation** — new searches return sources you have already seen — or when the
remaining gap is *named* rather than closed. Say which one happened. "I stopped because X is
paywalled and unverified" is a finding. Stopping silently reports partial coverage as complete.

## Common mistakes

- Caveats in a closing section while the summary states the same number as settled fact.
- Citing a blog's write-up of a survey instead of the survey.
- Treating a well-produced vendor page as neutral because it looks rigorous.
- Reporting only what was found, never what was missing or unreachable.
- Quoting a percentage without its denominator, sample size, or who paid for the study.
