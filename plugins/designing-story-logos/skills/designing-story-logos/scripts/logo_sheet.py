#!/usr/bin/env python3
"""Show SVG logos at real sizes on one HTML page, and warn about what a large drawing hides."""

from __future__ import annotations

import argparse
import base64
import html
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

SIZES = (256, 128, 64, 48, 32, 24, 16)
SMALL = 32
SHAPES = {"path", "circle", "ellipse", "rect", "line", "polyline", "polygon", "text", "image", "use"}
HIDDEN = {"defs", "mask", "clipPath", "symbol", "pattern", "marker"}
HEX = re.compile(r"^#[0-9a-fA-F]{6}$")


def tag(element: ET.Element) -> str:
    return element.tag.rsplit("}", 1)[-1] if isinstance(element.tag, str) else ""


def number(raw: str | None) -> float | None:
    try:
        return float(raw) if raw else None
    except ValueError:
        return None


def drawn(element: ET.Element, stroke: float | None, scale: float, found: list) -> None:
    """Collect (shape, stroke width in viewBox units) for everything that is painted."""
    if tag(element) in HIDDEN:
        return
    stroke = number(element.get("stroke-width")) or stroke
    # Good enough for a hint: a uniform scale(). Other transforms are ignored.
    for factor in re.findall(r"scale\(\s*([\d.]+)", element.get("transform", "")):
        scale *= float(factor)
    if tag(element) in SHAPES:
        found.append((tag(element), stroke * scale if stroke else None))
    for child in element:
        drawn(child, stroke, scale, found)


def check(path: Path, small_mark: bool) -> list[str]:
    root = ET.fromstring(path.read_text(encoding="utf-8"))
    if tag(root) != "svg":
        raise ValueError("this is not an SVG")
    notes = []
    box = [number(v) for v in re.split(r"[\s,]+", root.get("viewBox", "").strip())]
    if len(box) != 4 or None in box or box[2] <= 0 or box[3] <= 0:
        return ["no usable viewBox, so it cannot be scaled"]
    if abs(box[2] - box[3]) > 0.01 * box[2]:
        notes.append("the viewBox is not square")
    found: list = []
    drawn(root, None, 1.0, found)
    names = [name for name, _ in found]
    # One more than three: an app tile is a shape too.
    if len(found) > 4:
        notes.append(f"{len(found)} shapes: try to cut it to two or three")
    if "text" in names:
        notes.append("text needs a font: turn the letters into paths")
    if "image" in names:
        notes.append("a picture inside is not a vector")
    if any(k.rsplit("}", 1)[-1] == "href" and not v.startswith("#") for e in root.iter() for k, v in e.attrib.items()):
        notes.append("it links to something outside the file")
    widths = [width for _, width in found if width]
    if widths:
        size = SIZES[-1] if small_mark else SMALL + 16
        thin = min(widths) * size / box[2]
        if thin < 1.5:
            notes.append(f"the thinnest line is {thin:.1f} px at {size} px")
    return notes


def picture(source: str, ink: str, size: int) -> str:
    # As an image, a script inside the SVG cannot run, and ids of two logos cannot clash.
    data = base64.b64encode(source.replace("currentColor", ink).encode("utf-8")).decode("ascii")
    return f'<img alt="" width="{size}" height="{size}" src="data:image/svg+xml;base64,{data}">'


def row(path: Path, small: Path | None, ink: str, paper: str) -> str:
    large_source = path.read_text(encoding="utf-8")
    small_source = small.read_text(encoding="utf-8") if small else large_source
    lines = []
    for label, fore, back, tile in (("light", ink, paper, False), ("dark", paper, "#14161d", False), ("tile", paper, "#ffffff", True)):
        cells = []
        for size in SIZES:
            image = picture(small_source if size <= SMALL else large_source, fore, round(size * 0.76) if tile else size)
            style = f"width:{size}px;height:{size}px" + (f";background:{ink};border-radius:23%" if tile else "")
            cells.append(f'<figure><span style="{style}">{image}</span><figcaption>{size}</figcaption></figure>')
        lines.append(f'<div class="line" style="background:{back};color:{fore if not tile else ink}"><b>{label}</b>{"".join(cells)}</div>')
    return f"<section><h2>{html.escape(path.stem)}</h2>{''.join(lines)}</section>"


def color(raw: str) -> str:
    if not HEX.match(raw):
        raise argparse.ArgumentTypeError("use a color like #202065")
    return raw


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("logos", nargs="+", type=Path, help="SVG files. currentColor becomes the ink")
    parser.add_argument("--small", type=Path, help="SVG that replaces the logo up to 32 px. For one logo only")
    parser.add_argument("--ink", type=color, default="#202065")
    parser.add_argument("--paper", type=color, default="#faf8f3")
    parser.add_argument("--out", type=Path, default=Path("logo-sheet.html"))
    args = parser.parse_args()
    if args.small and len(args.logos) > 1:
        parser.error("--small belongs to one logo, so give only one")

    try:
        for path in [*args.logos, *([args.small] if args.small else [])]:
            for note in check(path, small_mark=path == args.small):
                print(f"{path.name}: {note}")
        rows = "".join(row(path, args.small, args.ink, args.paper) for path in args.logos)
        args.out.write_text(
            '<!doctype html><html lang="en"><meta charset="utf-8"><title>Logo sheet</title><style>'
            "body{margin:24px;font:13px system-ui;background:#fff;color:#222}h2{margin:28px 0 8px;font-size:18px}"
            ".line{display:flex;align-items:center;gap:26px;padding:18px;border:1px solid #ddd;margin-top:-1px}"
            "b{width:44px;font-weight:500}figure{margin:0;text-align:center}figcaption{margin-top:6px;opacity:.6}"
            "span{display:flex;align-items:center;justify-content:center}</style>" + rows + "</html>",
            encoding="utf-8",
        )
    except (OSError, ET.ParseError, ValueError) as exc:
        print(f"logo_sheet.py: {exc}", file=sys.stderr)
        return 1
    print(f"Wrote {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
