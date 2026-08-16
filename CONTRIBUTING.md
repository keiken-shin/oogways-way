# Contributing to oogways-way

`oogways-way` is a curated personal marketplace. Suggestions and pull requests are welcome, but inclusion remains at the maintainer's discretion.

## Propose a skill

Open a skill request describing:

- The user problem and concrete prompts that should trigger the skill.
- Why the workflow is reusable rather than project-specific.
- Required tools, network access, dependencies, and permissions.
- Which behavior is portable across Codex and Claude Code.

## Add a plugin

Use one installable plugin per skill:

```text
plugins/<plugin-name>/
├── .codex-plugin/plugin.json
├── .claude-plugin/plugin.json
└── skills/<skill-name>/
    ├── SKILL.md
    ├── references/        # optional
    ├── scripts/           # optional
    └── agents/openai.yaml # optional Codex metadata
```

Requirements:

1. Use the same kebab-case name for the plugin folder and both manifests.
2. Keep the skill self-contained. Installed plugins cannot depend on sibling plugin files.
3. Include only files needed to execute the workflow.
4. Use standard-library-only helper scripts when practical. Document unavoidable dependencies.
5. Never embed credentials, personal data, generated secrets, or unverifiable claims.
6. Add matching entries to `.agents/plugins/marketplace.json` and `.claude-plugin/marketplace.json`.
7. Keep plugin and marketplace versions aligned.
8. Update `README.md` and `CHANGELOG.md`.

## Validate a change

Run from the repository root:

```bash
python scripts/validate_marketplace.py
python -m unittest discover -s tests -v
```

If Claude Code is installed, also run:

```bash
claude plugin validate .
claude plugin validate ./plugins/<plugin-name>
```

For Codex, add the local checkout as a test marketplace, install the changed plugin, and start a new session before trying it.

## Release policy

Versions follow Semantic Versioning. Every release must update the plugin manifests, both marketplace catalogs, `CHANGELOG.md`, and the matching Git tag. Use a major version for breaking workflow changes, a minor version for new capabilities, and a patch version for compatible corrections.
