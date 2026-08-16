#!/usr/bin/env python3
"""Inventory a Markdown documentation tree and report structural drift signals."""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit

MARKDOWN_EXTENSIONS = {".md", ".mdx"}
IGNORED_DIRECTORIES = {
    ".git",
    ".hg",
    ".svn",
    ".next",
    ".nuxt",
    ".vitepress",
    "build",
    "coverage",
    "dist",
    "node_modules",
    "site",
    "vendor",
}
FENCE_RE = re.compile(r"^\s*(```|~~~)")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
HTML_HEADING_RE = re.compile(r"<h([1-6])\b[^>]*>(.*?)</h\1>", re.I | re.S)
MARKDOWN_LINK_RE = re.compile(r"(!?)\[([^\]]*)\]\(([^)]+)\)")
HTML_LINK_RE = re.compile(r"<(a|img)\b[^>]*?\b(?:href|src)=[\"']([^\"']+)[\"'][^>]*>", re.I)
FRONTMATTER_LINE_RE = re.compile(r"^([A-Za-z0-9_-]+):\s*(.*?)\s*$")
SCHEME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Audit Markdown docs for inventory, stale terms, and broken local references."
    )
    parser.add_argument("--root", default=".", help="Project root. Defaults to the current directory.")
    parser.add_argument(
        "--docs",
        help="Docs path relative to --root or an absolute path. Auto-detects common paths when omitted.",
    )
    parser.add_argument(
        "--stale-term",
        action="append",
        default=[],
        help="Retired or renamed term to find. Repeat for multiple terms.",
    )
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON.")
    parser.add_argument(
        "--fail-on-broken",
        action="store_true",
        help="Exit 1 when a local Markdown link or image target is missing.",
    )
    return parser.parse_args()


def detect_docs_root(project_root: Path, configured: str | None) -> Path:
    if configured:
        candidate = Path(configured)
        return (candidate if candidate.is_absolute() else project_root / candidate).resolve()

    for relative in ("docs", "documentation", "website/docs", "content/docs"):
        candidate = project_root / relative
        if candidate.is_dir():
            return candidate.resolve()
    return project_root.resolve()


def markdown_files(docs_root: Path) -> list[Path]:
    files: list[Path] = []
    for path in docs_root.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in MARKDOWN_EXTENSIONS:
            continue
        if any(part in IGNORED_DIRECTORIES for part in path.relative_to(docs_root).parts[:-1]):
            continue
        files.append(path)
    return sorted(files, key=lambda item: item.as_posix().lower())


def strip_code_fences(text: str) -> str:
    output: list[str] = []
    in_fence = False
    marker = ""
    for line in text.splitlines():
        match = FENCE_RE.match(line)
        if match:
            current = match.group(1)
            if not in_fence:
                in_fence = True
                marker = current[0]
            elif current[0] == marker:
                in_fence = False
            output.append("")
            continue
        output.append("" if in_fence else line)
    return "\n".join(output)


def parse_frontmatter(text: str) -> dict[str, str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    values: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            break
        match = FRONTMATTER_LINE_RE.match(line)
        if match:
            values[match.group(1).lower()] = match.group(2).strip().strip("\"'")
    return values


def extract_target(raw: str) -> str:
    value = raw.strip()
    if value.startswith("<") and ">" in value:
        return value[1 : value.index(">")]
    if " " in value:
        value = value.split(" ", 1)[0]
    return value.strip("\"'")


def is_external_or_dynamic(target: str) -> bool:
    return (
        not target
        or target.startswith(("#", "//"))
        or SCHEME_RE.match(target) is not None
        or any(token in target for token in ("{{", "}}", "${", "<%"))
    )


def candidate_paths(page: Path, docs_root: Path, project_root: Path, target: str) -> list[Path]:
    path_text = unquote(urlsplit(target).path)
    if not path_text:
        return []

    raw_path = Path(path_text.lstrip("/"))
    bases = [docs_root, project_root] if path_text.startswith("/") else [page.parent]
    candidates: list[Path] = []
    for base in bases:
        direct = (base / raw_path).resolve()
        candidates.append(direct)
        if path_text.endswith("/"):
            candidates.extend(direct / name for name in ("index.md", "index.mdx", "README.md"))
        elif not direct.suffix:
            candidates.extend(
                [
                    direct.with_suffix(".md"),
                    direct.with_suffix(".mdx"),
                    direct / "index.md",
                    direct / "index.mdx",
                    direct / "README.md",
                ]
            )
    deduped: list[Path] = []
    seen: set[str] = set()
    for item in candidates:
        key = str(item).lower()
        if key not in seen:
            seen.add(key)
            deduped.append(item)
    return deduped


def rel_display(path: Path, project_root: Path) -> str:
    try:
        return path.relative_to(project_root).as_posix()
    except ValueError:
        return path.as_posix()


def inspect_page(
    page: Path,
    docs_root: Path,
    project_root: Path,
    stale_terms: list[str],
) -> tuple[dict[str, object], list[dict[str, object]]]:
    text = page.read_text(encoding="utf-8", errors="replace")
    visible = strip_code_fences(text)
    frontmatter = parse_frontmatter(text)
    headings: list[dict[str, object]] = []
    for line in visible.splitlines():
        match = HEADING_RE.match(line)
        if match:
            headings.append({"level": len(match.group(1)), "text": match.group(2).strip(" #")})
    for match in HTML_HEADING_RE.finditer(visible):
        label = re.sub(r"<[^>]+>", " ", match.group(2))
        label = re.sub(r"\s+", " ", label).strip()
        headings.append({"level": int(match.group(1)), "text": label})

    refs: list[tuple[str, str]] = []
    for match in MARKDOWN_LINK_RE.finditer(visible):
        kind = "image" if match.group(1) else "link"
        refs.append((kind, extract_target(match.group(3))))
    for match in HTML_LINK_RE.finditer(visible):
        refs.append(("image" if match.group(1).lower() == "img" else "link", match.group(2).strip()))

    broken: list[dict[str, object]] = []
    external_links = 0
    local_links = 0
    images = 0
    seen_refs: set[tuple[str, str]] = set()
    for kind, target in refs:
        key = (kind, target)
        if key in seen_refs:
            continue
        seen_refs.add(key)
        if kind == "image":
            images += 1
        if is_external_or_dynamic(target):
            if target and not target.startswith("#"):
                external_links += 1
            continue
        local_links += 1
        candidates = candidate_paths(page, docs_root, project_root, target)
        if candidates and not any(candidate.exists() for candidate in candidates):
            broken.append(
                {
                    "page": rel_display(page, project_root),
                    "kind": kind,
                    "target": target,
                    "tried": [rel_display(candidate, project_root) for candidate in candidates],
                }
            )

    stale_hits: dict[str, int] = {}
    for term in stale_terms:
        count = len(re.findall(re.escape(term), visible, flags=re.I))
        if count:
            stale_hits[term] = count

    h1s = [heading for heading in headings if heading["level"] == 1]
    title = frontmatter.get("title") or (str(h1s[0]["text"]) if h1s else "")
    words = re.findall(r"\b[\w'-]+\b", re.sub(r"<[^>]+>", " ", visible))
    report: dict[str, object] = {
        "path": rel_display(page, project_root),
        "title": title,
        "description": frontmatter.get("description", ""),
        "words": len(words),
        "heading_count": len(headings),
        "h1_count": len(h1s),
        "local_references": local_links,
        "external_references": external_links,
        "images": images,
        "stale_terms": stale_hits,
    }
    return report, broken


def audit(args: argparse.Namespace) -> dict[str, object]:
    project_root = Path(args.root).resolve()
    docs_root = detect_docs_root(project_root, args.docs)
    if not docs_root.is_dir():
        raise FileNotFoundError(f"Docs directory does not exist: {docs_root}")

    pages: list[dict[str, object]] = []
    broken: list[dict[str, object]] = []
    stale_totals: Counter[str] = Counter()
    for page in markdown_files(docs_root):
        report, page_broken = inspect_page(page, docs_root, project_root, args.stale_term)
        pages.append(report)
        broken.extend(page_broken)
        stale_totals.update(report["stale_terms"])

    summary = {
        "page_count": len(pages),
        "word_count": sum(int(page["words"]) for page in pages),
        "pages_without_title": sum(1 for page in pages if not page["title"]),
        "pages_with_multiple_h1": sum(1 for page in pages if int(page["h1_count"]) > 1),
        "pages_with_description": sum(1 for page in pages if page["description"]),
        "image_references": sum(int(page["images"]) for page in pages),
        "broken_local_references": len(broken),
        "stale_term_hits": dict(stale_totals),
    }
    return {
        "project_root": project_root.as_posix(),
        "docs_root": docs_root.as_posix(),
        "summary": summary,
        "pages": pages,
        "broken_references": broken,
    }


def print_markdown(report: dict[str, object]) -> None:
    summary = report["summary"]
    print("# Documentation audit\n")
    print(f"- Project: `{report['project_root']}`")
    print(f"- Docs: `{report['docs_root']}`")
    print(f"- Pages: {summary['page_count']}")
    print(f"- Words: {summary['word_count']}")
    print(f"- Images referenced: {summary['image_references']}")
    print(f"- Broken local references: {summary['broken_local_references']}")
    print(f"- Pages with descriptions: {summary['pages_with_description']}/{summary['page_count']}")
    print(f"- Pages without a title/H1: {summary['pages_without_title']}")
    print(f"- Pages with multiple H1s: {summary['pages_with_multiple_h1']}\n")

    print("## Pages\n")
    print("| Page | Words | H1 | Images | Stale hits |")
    print("|---|---:|---:|---:|---:|")
    for page in report["pages"]:
        stale = sum(int(value) for value in page["stale_terms"].values())
        print(f"| `{page['path']}` | {page['words']} | {page['h1_count']} | {page['images']} | {stale} |")

    print("\n## Stale terms\n")
    stale_terms = summary["stale_term_hits"]
    if stale_terms:
        for term, count in stale_terms.items():
            print(f"- `{term}`: {count}")
    else:
        print("No configured stale terms found.")

    print("\n## Broken local references\n")
    if report["broken_references"]:
        for item in report["broken_references"]:
            print(f"- `{item['page']}` -> {item['kind']} `{item['target']}`")
    else:
        print("None found.")


def main() -> int:
    args = parse_args()
    try:
        report = audit(args)
    except (OSError, ValueError) as exc:
        print(f"audit_docs.py: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print_markdown(report)
    if args.fail_on_broken and report["summary"]["broken_local_references"]:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())