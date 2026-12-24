<p align="center">
  <img src="assets/readme-banner.png" alt="oogways-way — portable skills for thoughtful agents" width="100%">
</p>

<p align="center">
  <a href="https://github.com/keiken-shin/oogways-way/actions/workflows/validate.yml"><img alt="Validation" src="https://github.com/keiken-shin/oogways-way/actions/workflows/validate.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/badge/license-Apache--2.0-315B46"></a>
  <img alt="Codex compatible" src="https://img.shields.io/badge/Codex-compatible-E9DFC3">
  <img alt="Claude Code compatible" src="https://img.shields.io/badge/Claude_Code-compatible-D99A2B">
</p>

# oogways-way

A personal marketplace of portable, carefully built agent skills. Add the repository once, then install only the plugins you need.

The repository carries native catalogs and manifests for both Codex and Claude Code. Each plugin is self-contained, independently versioned, and normally contains one skill.

## Skill catalog

| Plugin | What it does | Version | Runtime |
|---|---|---:|---|
| [`build-market-ready-docs`](plugins/build-market-ready-docs/skills/build-market-ready-docs/SKILL.md) | Researches a market, establishes defensible positioning, and creates or refreshes trustworthy marketing, user, and developer documentation with current visual proof and layered QA. | `0.1.0` | Python 3 for optional helpers; standard library only |
| [`researching-with-sources`](plugins/researching-with-sources/skills/researching-with-sources/SKILL.md) | Produces trustworthy internet research by weighting source quality, tracing important numbers, calibrating claim strength, and naming unresolved evidence gaps. | `0.1.1` | No runtime dependencies |
| [`designing-story-logos`](plugins/designing-story-logos/skills/designing-story-logos/SKILL.md) | Find the true story of a product, cut it down to a few shapes, and test the logo at real sizes. | `0.1.0` | Python 3 for the optional size sheet; standard library only |
| [`animating-brush-logos`](plugins/animating-brush-logos/skills/animating-brush-logos/SKILL.md) | Direct and build brush-drawn logo animations that reveal, stay alive, and end as the real logo. | `0.1.0` | A browser; the player has no dependencies |
| [`directing-first-starts`](plugins/directing-first-starts/skills/directing-first-starts/SKILL.md) | Design and build first launches that feel like a short film and really set the app up. | `0.1.0` | No runtime dependencies |

## Install with Codex

Add the marketplace:

```bash
codex plugin marketplace add keiken-shin/oogways-way
```

Install the plugins you need:

```bash
codex plugin add build-market-ready-docs@oogways-way
codex plugin add researching-with-sources@oogways-way
codex plugin add designing-story-logos@oogways-way
codex plugin add animating-brush-logos@oogways-way
codex plugin add directing-first-starts@oogways-way
```

You can also start Codex and use `/plugins` to browse the `oogways-way` marketplace. Start a new Codex session after installation so the skill is loaded.

To refresh the marketplace later:

```bash
codex plugin marketplace upgrade oogways-way
codex plugin add build-market-ready-docs@oogways-way
codex plugin add researching-with-sources@oogways-way
codex plugin add designing-story-logos@oogways-way
codex plugin add animating-brush-logos@oogways-way
codex plugin add directing-first-starts@oogways-way
```

## Install with Claude Code

Add the marketplace at user scope:

```bash
claude plugin marketplace add keiken-shin/oogways-way --scope user
```

Install the plugins you need:

```bash
claude plugin install build-market-ready-docs@oogways-way --scope user
claude plugin install researching-with-sources@oogways-way --scope user
claude plugin install designing-story-logos@oogways-way --scope user
claude plugin install animating-brush-logos@oogways-way --scope user
claude plugin install directing-first-starts@oogways-way --scope user
```

For a shared project installation, run both commands with `--scope project`. For a machine-local project installation that is not committed, use `--scope local`.

Refresh and update later:

```bash
claude plugin marketplace update oogways-way
claude plugin update build-market-ready-docs@oogways-way
claude plugin update researching-with-sources@oogways-way
claude plugin update designing-story-logos@oogways-way
claude plugin update animating-brush-logos@oogways-way
claude plugin update directing-first-starts@oogways-way
```

Claude exposes the skill under the plugin namespace:

```text
/build-market-ready-docs:build-market-ready-docs
/researching-with-sources:researching-with-sources
/designing-story-logos:designing-story-logos
/animating-brush-logos:animating-brush-logos
/directing-first-starts:directing-first-starts
```

## Direct skill installation fallback

Native marketplace installation is preferred. If a marketplace command is unavailable, the repository also includes a dependency-free Python installer for direct user or project skill installation.

```bash
# User scope for both harnesses
python scripts/install.py --harness both --scope user

# Project scope for Codex
python scripts/install.py --harness codex --scope project --project-root /path/to/project

# Preview without writing
python scripts/install.py --harness both --scope project --dry-run

# Install a specific skill directly
python scripts/install.py --harness both --scope user --plugin researching-with-sources
```

On Unix-like systems, use `python3` if `python` is not your Python 3 launcher. On Windows, `scripts/install.ps1` resolves `python`, `py -3`, or `python3`. The shell wrapper uses `python3` by default.

Direct installation locations:

| Harness | User scope | Project scope |
|---|---|---|
| Codex | `~/.agents/skills/<skill>` | `<project>/.agents/skills/<skill>` |
| Claude Code | `~/.claude/skills/<skill>` | `<project>/.claude/skills/<skill>` |

## Repository layout

```text
oogways-way/
├── .agents/plugins/marketplace.json       # Codex marketplace
├── .claude-plugin/marketplace.json        # Claude Code marketplace
├── plugins/
│   ├── build-market-ready-docs/
│   │   ├── .codex-plugin/plugin.json
│   │   ├── .claude-plugin/plugin.json
│   │   ├── assets/
│   │   └── skills/build-market-ready-docs/
│   ├── animating-brush-logos/            # same layout
│   ├── designing-story-logos/            # same layout
│   ├── directing-first-starts/           # same layout
│   └── researching-with-sources/
│       ├── .codex-plugin/plugin.json
│       ├── .claude-plugin/plugin.json
│       └── skills/researching-with-sources/
├── scripts/                               # Portable install and validation tools
└── tests/                                 # Cross-platform smoke tests
```

## Trust and portability

- No telemetry, hosted service, authentication flow, or secrets.
- The bundled helper scripts use only the Python standard library.
- Market research requires a host with web browsing or web search. Without one, the skill stops at a source-needed plan rather than fabricating current claims.
- The core skill follows the open Agent Skills layout. Harness-specific manifests live beside it and do not alter its instructions.
- Generated branding is original and does not reproduce the Master Oogway character or other Kung Fu Panda artwork.

Review every skill and script before installing it. Agent skills can instruct a harness to read files, browse, execute commands, or edit a project when the user requests those workflows; the harness's normal sandbox and approval policy still applies.

## Add another skill

Create one new plugin directory under `plugins/`, include both manifests, keep the skill self-contained under `skills/<skill-name>/`, and add matching entries to both marketplace catalogs. See [CONTRIBUTING.md](CONTRIBUTING.md) for the checklist.

## Validate locally

```bash
python scripts/validate_marketplace.py
python -m unittest discover -s tests -v
claude plugin validate .
claude plugin validate ./plugins/build-market-ready-docs
claude plugin validate ./plugins/researching-with-sources
claude plugin validate ./plugins/designing-story-logos
claude plugin validate ./plugins/animating-brush-logos
claude plugin validate ./plugins/directing-first-starts
```

## License

Apache-2.0. See [LICENSE](LICENSE).
