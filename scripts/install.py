#!/usr/bin/env python3
"""Install an oogways-way skill directly at user or project scope."""

from __future__ import annotations

import argparse
import os
import shutil
import sys
from pathlib import Path


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
SUPPORTED_PLUGINS = (
    "build-market-ready-docs",
    "researching-with-sources",
    "designing-story-logos",
    "animating-brush-logos",
    "directing-first-starts",
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Direct-install fallback for oogways-way skills. Native Codex and Claude "
            "marketplace installation remains the preferred distribution path."
        )
    )
    parser.add_argument(
        "--harness",
        choices=("codex", "claude", "both"),
        required=True,
        help="Harness whose direct skill directory should receive the skill.",
    )
    parser.add_argument(
        "--scope",
        choices=("user", "project"),
        required=True,
        help="Install for the current user or into one project.",
    )
    parser.add_argument(
        "--plugin",
        choices=SUPPORTED_PLUGINS,
        default=SUPPORTED_PLUGINS[0],
        help="Plugin/skill to install.",
    )
    parser.add_argument(
        "--project-root",
        type=Path,
        default=Path.cwd(),
        help="Project root for project scope. Defaults to the current directory.",
    )
    parser.add_argument("--force", action="store_true", help="Replace an existing installed skill.")
    parser.add_argument("--dry-run", action="store_true", help="Print destinations without writing.")
    return parser.parse_args()


def user_skill_root(harness: str) -> Path:
    if harness == "codex":
        return Path.home() / ".agents" / "skills"
    claude_root = Path(os.environ.get("CLAUDE_CONFIG_DIR", Path.home() / ".claude"))
    return claude_root / "skills"


def project_skill_root(harness: str, project_root: Path) -> Path:
    return project_root / (".agents" if harness == "codex" else ".claude") / "skills"


def destinations(args: argparse.Namespace) -> list[tuple[str, Path]]:
    harnesses = ("codex", "claude") if args.harness == "both" else (args.harness,)
    project_root = args.project_root.expanduser().resolve()
    result: list[tuple[str, Path]] = []
    for harness in harnesses:
        root = user_skill_root(harness) if args.scope == "user" else project_skill_root(harness, project_root)
        result.append((harness, root / args.plugin))
    return result


def safe_replace(destination: Path, expected_parent: Path) -> None:
    resolved = destination.resolve()
    parent = expected_parent.resolve()
    if resolved.parent != parent or resolved.name not in SUPPORTED_PLUGINS:
        raise RuntimeError(f"Refusing to replace unexpected destination: {resolved}")
    shutil.rmtree(resolved)


def install(args: argparse.Namespace) -> int:
    source = REPOSITORY_ROOT / "plugins" / args.plugin / "skills" / args.plugin
    if not (source / "SKILL.md").is_file():
        print(f"install.py: source skill is incomplete: {source}", file=sys.stderr)
        return 2

    planned = destinations(args)
    for harness, destination in planned:
        print(f"{harness}: {source} -> {destination}")

    if args.dry_run:
        return 0

    conflicts = [destination for _, destination in planned if destination.exists()]
    if conflicts and not args.force:
        for destination in conflicts:
            print(
                f"install.py: destination exists (use --force to replace): {destination}",
                file=sys.stderr,
            )
        return 2

    for _, destination in planned:
        destination.parent.mkdir(parents=True, exist_ok=True)
        if destination.exists():
            safe_replace(destination, destination.parent)
        shutil.copytree(source, destination)

    print("Installation complete. Restart the harness if the new skill is not detected automatically.")
    return 0


def main() -> int:
    return install(parse_args())


if __name__ == "__main__":
    raise SystemExit(main())
