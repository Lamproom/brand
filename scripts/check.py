#!/usr/bin/env python3
"""Verify generated Lamproom brand assets, SVGs, dimensions, contrast, and bar-anchor parity."""

from __future__ import annotations

import json
import re
import struct
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def png_dimensions(path: Path) -> tuple[int, int]:
    data = path.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise AssertionError(f"{path} is not a PNG")
    w, h = struct.unpack(">II", data[16:24])
    return (w, h)


def parse_hex(hx: str) -> tuple[int, int, int]:
    hx = hx.lstrip("#")
    return (int(hx[0:2], 16), int(hx[2:4], 16), int(hx[4:6], 16))


def contrast(a_hex: str, b_hex: str) -> float:
    def lum(c: tuple[int, int, int]) -> float:
        def ch(v: int) -> float:
            s = v / 255.0
            return s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4

        return 0.2126 * ch(c[0]) + 0.7152 * ch(c[1]) + 0.0722 * ch(c[2])

    la, lb = lum(parse_hex(a_hex)), lum(parse_hex(b_hex))
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def check_palette_and_bar_anchor(errors: list[str]) -> None:
    pal_path = ROOT / "tokens" / "palette.json"
    if not pal_path.is_file():
        errors.append("Missing tokens/palette.json")
        return

    pal = json.loads(pal_path.read_text())
    dark = pal["colors"]["dark"]
    signal = pal["colors"]["signal"]

    for bg_name in ("panel", "tile", "well"):
        bg = dark[bg_name]
        for fg_name, fg in [
            ("fg", dark["fg"]),
            ("bright", dark["bright"]),
            ("dim", dark["dim"]),
            ("go", signal["go"]),
            ("caution", signal["caution"]),
            ("stop", signal["stop"]),
            ("frost", signal["frost"]),
        ]:
            ratio = contrast(fg, bg)
            if ratio < 4.5:
                errors.append(f"Contrast below 4.5:1 for {fg_name} on {bg_name}: {ratio:.2f}")

        for lamp_name, lamp in [
            ("idle", dark["idle"]),
            ("go", signal["go"]),
            ("stop", signal["stop"]),
            ("frost", signal["frost"]),
            ("violet", signal["violet"]),
        ]:
            ratio = contrast(lamp, bg)
            if ratio < 3.0:
                errors.append(f"Lamp contrast below 3.0:1 for {lamp_name} on {bg_name}: {ratio:.2f}")

    # Verify byte-for-byte parity when sibling bar-anchor clone exists
    rs_palette = ROOT.parent / "bar-anchor" / "src" / "palette.rs"
    if rs_palette.is_file():
        text = rs_palette.read_text()
        matches = re.findall(
            r"pub const (\w+): Rgb = \(0x([0-9a-fA-F]{2}), 0x([0-9a-fA-F]{2}), 0x([0-9a-fA-F]{2})\);",
            text,
        )
        rust_hex = {name: f"#{r}{g}{b}".lower() for name, r, g, b in matches}
        mapping = {
            "PANEL": dark["panel"],
            "BORDER": dark["border"],
            "TILE": dark["tile"],
            "TILE_HOVER": dark["tileHover"],
            "MENU": dark["menu"],
            "WELL": dark["well"],
            "TRACK": dark["track"],
            "FG": dark["fg"],
            "BRIGHT": dark["bright"],
            "DIM": dark["dim"],
            "INK": dark["ink"],
            "ACCENT": signal["accent"],
            "GO": signal["go"],
            "CAUTION": signal["caution"],
            "STOP": signal["stop"],
            "FROST": signal["frost"],
            "VIOLET": signal["violet"],
            "IDLE": dark["idle"],
            "HINT": dark["hint"],
        }
        for key, expected in mapping.items():
            got = rust_hex.get(key)
            if got != expected.lower():
                errors.append(f"bar-anchor parity mismatch for {key}: palette.rs={got} palette.json={expected}")


def check_single_ci_yml(path: Path, require_ignore_md: bool, errors: list[str]) -> None:
    text = path.read_text()
    for line in text.splitlines():
        stripped = line.split("#", 1)[0].strip()
        if stripped == "cancel-in-progress: true":
            errors.append(
                f"{path}: unconditional cancel-in-progress: true cancels main/master runs and turns badges red"
            )

    in_paths_ignore = False
    paths_ignore_indent = 0
    for lineno, line in enumerate(text.splitlines(), 1):
        code = line.split("#", 1)[0]
        if not code.strip():
            continue
        indent = len(code) - len(code.lstrip())
        s = code.strip()
        if s == "paths-ignore:":
            in_paths_ignore = True
            paths_ignore_indent = indent
            continue
        if in_paths_ignore:
            if indent <= paths_ignore_indent and not s.startswith("-"):
                in_paths_ignore = False
            elif s.startswith("-") and "!" in s:
                errors.append(f"{path}:{lineno}: negation pattern {s} inside paths-ignore (use paths: instead)")

    if require_ignore_md and '"**.md"' not in text and '"!**.md"' not in text and "'**.md'" not in text and "'!**.md'" not in text:
        errors.append(f"{path}: must ignore markdown edits (**.md in paths-ignore or !**.md in paths)")


def check_ci_workflows(entries: list[dict], errors: list[str]) -> None:
    brand_ci = ROOT / ".github" / "workflows" / "ci.yml"
    if not brand_ci.is_file():
        errors.append(f"Missing workflow: {brand_ci}")
    else:
        check_single_ci_yml(brand_ci, require_ignore_md=False, errors=errors)

    for entry in entries:
        slug = entry["slug"]
        if slug in ("lamproom", "brand"):
            continue
        sibling_ci = ROOT.parent / slug / ".github" / "workflows" / "ci.yml"
        if sibling_ci.is_file():
            check_single_ci_yml(sibling_ci, require_ignore_md=True, errors=errors)


def main() -> int:
    errors: list[str] = []

    catalog_path = ROOT / "catalog.json"
    if not catalog_path.is_file():
        print("error: missing catalog.json", file=sys.stderr)
        return 1

    entries = json.loads(catalog_path.read_text())["entries"]
    mark_slugs = [e["slug"] for e in entries if e.get("hasMark")]
    all_slugs = [e["slug"] for e in entries]

    expected_svgs: list[Path] = []
    for slug in mark_slugs:
        expected_svgs.extend([
            ROOT / "marks" / slug / "mark.svg",
            ROOT / "marks" / slug / "mark-mono-light.svg",
            ROOT / "marks" / slug / "mark-mono-dark.svg",
            ROOT / "lockups" / f"{slug}-dark.svg",
            ROOT / "lockups" / f"{slug}-light.svg",
        ])

    for svg in expected_svgs:
        if not svg.is_file():
            errors.append(f"Missing SVG: {svg}")
            continue
        text = svg.read_text()
        if "<text" in text:
            errors.append(f"Unexpected <text> element in {svg}")
        try:
            ET.fromstring(text)
        except ET.ParseError as exc:
            errors.append(f"Invalid XML in {svg}: {exc}")

    expected_pngs: list[tuple[Path, tuple[int, int]]] = []
    for slug in mark_slugs:
        expected_pngs.append((ROOT / "marks" / slug / "avatar-512.png", (512, 512)))
        expected_pngs.append((ROOT / "marks" / slug / "icon-256.png", (256, 256)))
        expected_pngs.append((ROOT / "marks" / slug / "icon-64.png", (64, 64)))
        expected_pngs.append((ROOT / "lockups" / f"{slug}-dark.png", (1280, 240)))
        expected_pngs.append((ROOT / "lockups" / f"{slug}-light.png", (1280, 240)))

    for slug in all_slugs:
        expected_pngs.append((ROOT / "headers" / f"{slug}-dark.png", (1200, 280)))
        expected_pngs.append((ROOT / "headers" / f"{slug}-light.png", (1200, 280)))
        expected_pngs.append((ROOT / "social" / f"{slug}.png", (1280, 640)))

    for png, dims in expected_pngs:
        if not png.is_file():
            errors.append(f"Missing PNG: {png}")
            continue
        got = png_dimensions(png)
        if got != dims:
            errors.append(f"{png}: expected {dims}, got {got}")

    for slug in mark_slugs:
        ico = ROOT / "marks" / slug / "favicon.ico"
        if not ico.is_file() or ico.read_bytes()[:4] != b"\x00\x00\x01\x00":
            errors.append(f"Missing or invalid ICO: {ico}")

    for ext in ("*.md", "*.svg", "*.py", "*.json", "*.css", "*.yml"):
        for f in ROOT.rglob(ext):
            s = f.read_text()
            if "\u2014" in s or "\u2013" in s:
                errors.append(f"Disallowed em/en dash in {f}")

    mk = ROOT / "Makefile"
    if mk.is_file():
        s = mk.read_text()
        if "\u2014" in s or "\u2013" in s:
            errors.append(f"Disallowed em/en dash in {mk}")

    for doc_name in ("README.md", "BRAND.md"):
        doc = ROOT / doc_name
        if not doc.is_file():
            continue
        content = doc.read_text()
        for link in re.findall(r'(?:src|href)="([^"]+)"|\[[^\]]*\]\(([^)]+)\)', content):
            target = link[0] or link[1]
            if not target or target.startswith(("http://", "https://", "#")):
                continue
            resolved = (ROOT / target).resolve()
            if not resolved.exists():
                errors.append(f"Broken relative link in {doc_name}: {target}")

    check_palette_and_bar_anchor(errors)
    check_ci_workflows(entries, errors)

    if errors:
        for err in errors:
            print(f"error: {err}", file=sys.stderr)
        return 1

    print(
        f"check OK: {len(expected_svgs)} SVGs, {len(expected_pngs)} PNGs, "
        f"{len(mark_slugs)} ICOs, WCAG contrast and bar-anchor parity verified."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
