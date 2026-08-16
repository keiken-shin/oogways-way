#!/usr/bin/env python3
"""Validate the dual Codex and Claude Code marketplace repository."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?(?:\+[0-9A-Za-z.-]+)?$")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
PLACEHOLDERS = ("[" + "TODO:", "YOUR_" + "HANDLE", "example" + ".com", "Local " + "developer")


class ValidationError(Exception):
    """Raised for a marketplace validation failure."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValidationError(message)


def load_json(path: Path) -> dict[str, Any]:
    require(path.is_file(), f"Missing JSON file: {path.relative_to(ROOT)}")
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValidationError(f"Invalid JSON in {path.relative_to(ROOT)}: {exc}") from exc
    require(isinstance(payload, dict), f"Expected an object in {path.relative_to(ROOT)}")
    return payload


def parse_frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    require(lines and lines[0].strip() == "---", f"Missing YAML frontmatter: {path.relative_to(ROOT)}")
    values: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if ":" in line and not line.startswith((" ", "\t")):
            key, value = line.split(":", 1)
            values[key.strip()] = value.strip().strip("\"'")
    else:
        raise ValidationError(f"Unclosed YAML frontmatter: {path.relative_to(ROOT)}")
    return values


def local_path(raw: str, label: str) -> Path:
    require(raw.startswith("./"), f"{label} must start with './': {raw}")
    candidate = (ROOT / raw[2:]).resolve()
    try:
        candidate.relative_to(ROOT.resolve())
    except ValueError as exc:
        raise ValidationError(f"{label} escapes the repository: {raw}") from exc
    require(candidate.is_dir(), f"{label} does not exist: {raw}")
    return candidate


def validate_skill(skill_dir: Path) -> None:
    skill_file = skill_dir / "SKILL.md"
    require(skill_file.is_file(), f"Missing SKILL.md: {skill_file.relative_to(ROOT)}")
    metadata = parse_frontmatter(skill_file)
    require(metadata.get("name") == skill_dir.name, f"Skill name does not match folder: {skill_dir.name}")
    require(bool(metadata.get("description")), f"Skill description is empty: {skill_dir.name}")
    require(len(skill_file.read_text(encoding="utf-8").splitlines()) < 500, f"SKILL.md exceeds 499 lines: {skill_dir.name}")

    for match in LINK_RE.finditer(skill_file.read_text(encoding="utf-8")):
        target = match.group(1).split("#", 1)[0].strip()
        if not target or "://" in target or target.startswith(("#", "mailto:")):
            continue
        require((skill_dir / target).exists(), f"Broken skill link in {skill_dir.name}: {target}")


def validate_plugin(plugin_dir: Path, expected_name: str, expected_version: str) -> None:
    codex = load_json(plugin_dir / ".codex-plugin" / "plugin.json")
    claude = load_json(plugin_dir / ".claude-plugin" / "plugin.json")
    for host, manifest in (("Codex", codex), ("Claude", claude)):
        require(manifest.get("name") == expected_name, f"{host} plugin name mismatch for {expected_name}")
        require(manifest.get("version") == expected_version, f"{host} plugin version mismatch for {expected_name}")
        require(bool(manifest.get("description")), f"{host} plugin description is missing for {expected_name}")
        author = manifest.get("author")
        require(isinstance(author, dict) and bool(author.get("name")), f"{host} plugin author is missing for {expected_name}")

    skills_dir = plugin_dir / "skills"
    require(skills_dir.is_dir(), f"Plugin has no skills directory: {expected_name}")
    skill_dirs = sorted(path for path in skills_dir.iterdir() if path.is_dir())
    require(bool(skill_dirs), f"Plugin contains no skills: {expected_name}")
    for skill_dir in skill_dirs:
        validate_skill(skill_dir)

    interface = codex.get("interface", {})
    for key in ("composerIcon", "logo", "logoDark"):
        value = interface.get(key)
        if value:
            require((plugin_dir / value).is_file(), f"Codex {key} asset is missing for {expected_name}: {value}")


def validate_repository() -> None:
    codex_market = load_json(ROOT / ".agents" / "plugins" / "marketplace.json")
    claude_market = load_json(ROOT / ".claude-plugin" / "marketplace.json")
    require(codex_market.get("name") == "oogways-way", "Codex marketplace must be named oogways-way")
    require(claude_market.get("name") == "oogways-way", "Claude marketplace must be named oogways-way")

    codex_entries = codex_market.get("plugins")
    claude_entries = claude_market.get("plugins")
    require(isinstance(codex_entries, list) and codex_entries, "Codex marketplace has no plugins")
    require(isinstance(claude_entries, list) and claude_entries, "Claude marketplace has no plugins")

    codex_by_name = {entry.get("name"): entry for entry in codex_entries}
    claude_by_name = {entry.get("name"): entry for entry in claude_entries}
    require(set(codex_by_name) == set(claude_by_name), "Codex and Claude catalogs list different plugins")
    require(None not in codex_by_name, "Marketplace entry is missing a name")

    for name in sorted(codex_by_name):
        require(bool(NAME_RE.fullmatch(name)), f"Invalid plugin name: {name}")
        codex_entry = codex_by_name[name]
        claude_entry = claude_by_name[name]
        source = codex_entry.get("source")
        require(isinstance(source, dict) and source.get("source") == "local", f"Invalid Codex source for {name}")
        plugin_dir = local_path(str(source.get("path", "")), f"Codex source for {name}")
        claude_dir = local_path(str(claude_entry.get("source", "")), f"Claude source for {name}")
        require(plugin_dir == claude_dir, f"Catalog source mismatch for {name}")
        version = str(claude_entry.get("version", ""))
        require(bool(SEMVER_RE.fullmatch(version)), f"Invalid Claude marketplace version for {name}: {version}")
        validate_plugin(plugin_dir, name, version)

    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for placeholder in PLACEHOLDERS:
            require(placeholder not in text, f"Placeholder '{placeholder}' remains in {path.relative_to(ROOT)}")


def main() -> int:
    try:
        validate_repository()
    except (OSError, ValidationError) as exc:
        print(f"validate_marketplace.py: {exc}", file=sys.stderr)
        return 1
    print("Validated oogways-way: Codex and Claude catalogs are aligned.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
