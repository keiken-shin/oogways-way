## What changed

Describe the user-facing workflow change and the reason for it.

## Compatibility

- [ ] Codex manifest and marketplace entry updated
- [ ] Claude Code manifest and marketplace entry updated
- [ ] User and project scopes considered
- [ ] Windows, macOS, and Linux paths considered

## Verification

- [ ] `python scripts/validate_marketplace.py`
- [ ] `python -m unittest discover -s tests -v`
- [ ] `claude plugin validate .` when Claude Code is available
- [ ] `CHANGELOG.md` updated

## Safety

- [ ] No secrets or personal data added
- [ ] New scripts and permissions are documented
- [ ] External claims have sources or are clearly marked as hypotheses
