# Deliverable templates

## Contents

- Research and implementation brief
- Product-truth ledger
- Competitor evidence matrix
- Message spine
- Page brief
- Asset storyboard
- Acceptance plan
- Final handoff

Use these structures as working artifacts. Remove prompts and empty sections from shipped reader-facing documentation.

## Research and implementation brief

```markdown
# <Project>: documentation research and implementation brief

Date: <YYYY-MM-DD>
Mode: <greenfield | refresh>
Scope: <marketing | full docs | named subset>
Authoritative product version/branch: <value>

## Decision to improve

<Who is deciding or acting, what do they need, and what blocks them?>

## Product truth

<Current behavior, change summary, evidence sources, and unknowns.>

## Market evidence

<Direct competitors, substitutes, status quo, category conventions, trust risks, citations.>

## Position

<Chosen wedge, alternatives considered, reason, message spine, and proof ladder.>

## Documentation model

<Audience paths, page jobs, navigation, URLs to preserve, redirects.>

## Writing rules

<Product nouns, tone, evidence rules, prohibited claims, limitation language.>

## Visual proof

<Hero screen, workflow beats, data source, privacy controls, deprecated assets.>

## Search and sharing

<Metadata, canonical, social image, sitemap/robots, structured-data constraints.>

## Implementation plan

<Files, framework, generation, scripts, dependencies, branch.>

## Acceptance criteria

<Accuracy, build, links, copy, accessibility, responsive, visual, asset, repository state.>
```

## Product-truth ledger

```markdown
| Claim/behavior | Evidence path or URL | Type | Confidence | Allowed wording | Surfaces |
|---|---|---|---:|---|---|
```

Use evidence types Observable, Tested, Source-backed, Release-backed, Inferred, or Unknown.

## Competitor evidence matrix

```markdown
| Alternative | Audience | Lead promise | Product proof | CTA | Trust mechanism | Gap/opportunity | Source + date |
|---|---|---|---|---|---|---|---|
```

Follow with:

```markdown
### Observations

- <Source-backed fact>

### Inferences

- <Interpretation, explicitly labeled>

### Documentation decisions

- <Action caused by the evidence>
```

## Message spine

```markdown
For <audience>
who need <job>,
<Product> is <category/frame>
that <distinct outcome>
because <observable mechanism/proof>,
unlike <alternative/status quo>,
while <trust boundary or tradeoff>.

Primary promise: <one sentence>
Mechanism: <one sentence>
Concrete example: <one row/object/workflow>
Control/review proof: <one sentence>
Recovery/boundary: <one sentence>
Primary action: <specific CTA>
```

## Page brief

```markdown
# Page brief: <title>

URL:
Primary audience:
Reader job:
Entry context:
Desired next action:
Current misconception or risk:
One-sentence answer:
Required proof:
Required product labels/examples:
Sections in objection order:
Links in:
Links out:
Metadata title/description:
Visual asset and alt intent:
Acceptance checks:
```

## Asset storyboard

```markdown
| Beat | Product state | Reader should notice | Interaction | Hold/duration | Safety/privacy note |
|---|---|---|---|---:|---|
```

Keep one workflow per recording.

## Acceptance plan

```markdown
| Layer | Check | Command/method | Expected result | Actual result |
|---|---|---|---|---|
| Accuracy | Retired terms absent | rg/audit | Only intentional history | |
| Build | Docs build | <command> | Exit 0 | |
| Links | Local refs/assets | audit/checker | 0 broken | |
| Copy | Claims and UI labels | ledger + scan | Verified/consistent | |
| Accessibility | Keyboard/contrast/reflow | browser + calculator | Target met | |
| Responsive | Desktop/mobile | capture/runtime | No overflow/clipping | |
| Assets | Current/private/readable | visual inspection | Pass | |
| Repository | Scoped diff | git status/diff | Unrelated work preserved | |
```

## Final handoff

```markdown
Outcome: <what changed for the reader>
Position: <chosen wedge>
Branch/commit state: <exact state>
Changed: <source pages, build files, scripts, assets>
Research: <brief and key current sources>
Verified: <commands and results>
Review verdict: <ship/no-ship and resolver status>
Preserved: <unrelated or historical material>
Open: <remaining owner decisions or unstable claims>
```