#!/usr/bin/env python3
"""Build all Lamproom brand marks, wordmark lockups, headers, and social cards."""

from __future__ import annotations

import base64
import json
import re
import subprocess
import tempfile
from pathlib import Path

import gi

gi.require_version("HarfBuzz", "0.0")
from gi.repository import HarfBuzz as hb  # noqa: E402
from fontTools.pens.svgPathPen import SVGPathPen  # noqa: E402
from fontTools.pens.transformPen import TransformPen  # noqa: E402
from fontTools.ttLib import TTFont  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
FONTS_DIR = ROOT / "fonts"
MARKS_DIR = ROOT / "marks"
LOCKUPS_DIR = ROOT / "lockups"
HEADERS_DIR = ROOT / "headers"
SOCIAL_DIR = ROOT / "social"
CATALOG_PATH = ROOT / "catalog.json"

TILE_COLOR = '<rect x="4" y="4" width="120" height="120" rx="30" fill="#1b1d20" stroke="#4c566a" stroke-width="4"/>'
TILE_MONO = '<rect x="7" y="7" width="114" height="114" rx="28" fill="none" stroke="#ffffff" stroke-width="6"/>'


def svg_wrap(body: str, defs: str = "", viewbox: str = "0 0 128 128", width: int = 128, height: int = 128) -> str:
    defs_block = f"  <defs>\n{defs}\n  </defs>\n" if defs else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}" width="{width}" height="{height}">\n'
        f"{defs_block}"
        f"{body}\n"
        f"</svg>\n"
    )


def build_lamproom_parts(prefix: str = "lamproom", mono: bool = False) -> tuple[str, str]:
    if not mono:
        body = "\n".join([
            '  <circle cx="64" cy="64" r="58" fill="#1b1d20" stroke="#4c566a" stroke-width="4"/>',
            '  <path d="M 27 48 A 45 45 0 0 1 48 27" fill="none" stroke="#88c0d0" stroke-width="7" stroke-linecap="round"/>',
            '  <path d="M 80 27 A 45 45 0 0 1 101 48" fill="none" stroke="#88c0d0" stroke-width="7" stroke-linecap="round"/>',
            '  <path d="M 101 80 A 45 45 0 0 1 80 101" fill="none" stroke="#4c566a" stroke-width="7" stroke-linecap="round"/>',
            '  <path d="M 48 101 A 45 45 0 0 1 27 80" fill="none" stroke="#4c566a" stroke-width="7" stroke-linecap="round"/>',
            '  <circle cx="64" cy="19" r="3.5" fill="#a3be8c"/>',
            '  <circle cx="109" cy="64" r="3.5" fill="#88c0d0"/>',
            '  <circle cx="64" cy="109" r="3.5" fill="#bf616a"/>',
            '  <circle cx="19" cy="64" r="3.5" fill="#b48ead"/>',
            '  <circle cx="64" cy="64" r="30" fill="none" stroke="#d8dee9" stroke-width="2.5" opacity="0.35"/>',
            '  <circle cx="64" cy="64" r="22" fill="#ebcb8b" opacity="0.18"/>',
            '  <circle cx="64" cy="64" r="16" fill="#ebcb8b"/>',
            '  <circle cx="59" cy="59" r="4.5" fill="#eceeed" opacity="0.9"/>',
        ])
        return "", body

    body = "\n".join([
        '  <circle cx="64" cy="64" r="56" fill="none" stroke="#ffffff" stroke-width="5"/>',
        '  <path d="M 27 48 A 45 45 0 0 1 48 27" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round"/>',
        '  <path d="M 80 27 A 45 45 0 0 1 101 48" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round"/>',
        '  <path d="M 101 80 A 45 45 0 0 1 80 101" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity="0.55"/>',
        '  <path d="M 48 101 A 45 45 0 0 1 27 80" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity="0.55"/>',
        '  <circle cx="64" cy="19" r="4" fill="#ffffff"/>',
        '  <circle cx="109" cy="64" r="4" fill="#ffffff"/>',
        '  <circle cx="64" cy="109" r="4" fill="#ffffff"/>',
        '  <circle cx="19" cy="64" r="4" fill="#ffffff"/>',
        '  <circle cx="64" cy="64" r="30" fill="none" stroke="#ffffff" stroke-width="2.5" opacity="0.5"/>',
        '  <circle cx="64" cy="64" r="16" fill="#ffffff"/>',
        '  <circle cx="59" cy="59" r="4.5" fill="#000000"/>',
    ])
    return "", body


def build_roundhouse_parts(prefix: str = "roundhouse", mono: bool = False) -> tuple[str, str]:
    if not mono:
        body = "\n".join([
            f"  {TILE_COLOR}",
            '  <circle cx="64" cy="64" r="38" fill="#15171a" stroke="#4c566a" stroke-width="4"/>',
            '  <path d="M64 17 V29 M97 31 L89 39 M111 64 H99 M97 97 L89 89 M31 97 L39 89 M17 64 H29 M31 31 L39 39" stroke="#88c0d0" stroke-width="5" stroke-linecap="round"/>',
            '  <line x1="33" y1="64" x2="95" y2="64" stroke="#d8dee9" stroke-width="6.5" stroke-linecap="round"/>',
            '  <circle cx="64" cy="64" r="10.5" fill="#a3be8c"/>',
        ])
        return "", body

    body = "\n".join([
        f"  {TILE_MONO}",
        '  <circle cx="64" cy="64" r="36" fill="none" stroke="#ffffff" stroke-width="4.5"/>',
        '  <path d="M64 18 V29 M96 32 L89 39 M110 64 H99 M96 96 L89 89 M32 96 L39 89 M18 64 H29 M32 32 L39 39" stroke="#ffffff" stroke-width="5" stroke-linecap="round"/>',
        '  <line x1="33" y1="64" x2="95" y2="64" stroke="#ffffff" stroke-width="7" stroke-linecap="round"/>',
        '  <circle cx="64" cy="64" r="11" fill="#ffffff"/>',
        '  <circle cx="64" cy="64" r="3.5" fill="#000000"/>',
    ])
    return "", body


def build_switchyard_parts(prefix: str = "switchyard", mono: bool = False) -> tuple[str, str]:
    if not mono:
        body = "\n".join([
            f"  {TILE_COLOR}",
            '  <path d="M50 105 H78 M64 96 V105" stroke="#4c566a" stroke-width="4.5" stroke-linecap="round"/>',
            '  <rect x="40" y="17" width="48" height="79" rx="22" fill="#15171a" stroke="#4c566a" stroke-width="3.5"/>',
            '  <circle cx="64" cy="34" r="8.5" fill="#bf616a"/>',
            '  <circle cx="64" cy="56" r="8.5" fill="#ebcb8b"/>',
            '  <circle cx="64" cy="78" r="8.5" fill="#a3be8c"/>',
        ])
        return "", body

    body = "\n".join([
        f"  {TILE_MONO}",
        '  <path d="M50 105 H78 M64 95 V105" stroke="#ffffff" stroke-width="5" stroke-linecap="round"/>',
        '  <rect x="40" y="18" width="48" height="77" rx="22" fill="#ffffff"/>',
        '  <circle cx="64" cy="35" r="9.5" fill="#000000"/>',
        '  <circle cx="64" cy="35" r="5" fill="#ffffff"/>',
        '  <circle cx="64" cy="56.5" r="9.5" fill="#000000"/>',
        '  <circle cx="64" cy="56.5" r="5" fill="#ffffff"/>',
        '  <circle cx="64" cy="78" r="9.5" fill="#000000"/>',
        '  <circle cx="64" cy="78" r="5" fill="#ffffff"/>',
    ])
    return "", body


def build_waybill_parts(prefix: str = "waybill", mono: bool = False) -> tuple[str, str]:
    if not mono:
        body = "\n".join([
            f"  {TILE_COLOR}",
            '  <path d="M30 22 H80 L98 40 V104 H30 Z" fill="#15171a" stroke="#4c566a" stroke-width="3.5" stroke-linejoin="round"/>',
            '  <path d="M80 22 V40 H98" fill="none" stroke="#4c566a" stroke-width="3" stroke-linejoin="round"/>',
            '  <line x1="47" y1="36" x2="47" y2="90" stroke="#88c0d0" stroke-width="3.5" stroke-linecap="round"/>',
            '  <circle cx="47" cy="40" r="6" fill="#a3be8c"/>',
            '  <rect x="41" y="57" width="12" height="12" rx="2.5" fill="#ebcb8b"/>',
            '  <circle cx="47" cy="86" r="6" fill="#88c0d0"/>',
            '  <line x1="62" y1="40" x2="82" y2="40" stroke="#9ea6b2" stroke-width="4" stroke-linecap="round"/>',
            '  <line x1="62" y1="63" x2="86" y2="63" stroke="#ebcb8b" stroke-width="4" stroke-linecap="round"/>',
            '  <line x1="62" y1="86" x2="78" y2="86" stroke="#9ea6b2" stroke-width="4" stroke-linecap="round"/>',
        ])
        return "", body

    body = "\n".join([
        f"  {TILE_MONO}",
        '  <path d="M30 22 H80 L98 40 V104 H30 Z" fill="none" stroke="#ffffff" stroke-width="4.5" stroke-linejoin="round"/>',
        '  <path d="M80 22 V40 H98" fill="none" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"/>',
        '  <line x1="47" y1="37" x2="47" y2="90" stroke="#ffffff" stroke-width="3.5" stroke-linecap="round"/>',
        '  <circle cx="47" cy="41" r="5.5" fill="#ffffff"/>',
        '  <rect x="41.5" y="57.5" width="11" height="11" rx="2" fill="#ffffff"/>',
        '  <circle cx="47" cy="86" r="5.5" fill="#ffffff"/>',
        '  <line x1="62" y1="41" x2="81" y2="41" stroke="#ffffff" stroke-width="4.5" stroke-linecap="round"/>',
        '  <line x1="62" y1="63" x2="86" y2="63" stroke="#ffffff" stroke-width="4.5" stroke-linecap="round"/>',
        '  <line x1="62" y1="86" x2="78" y2="86" stroke="#ffffff" stroke-width="4.5" stroke-linecap="round"/>',
    ])
    return "", body


def build_credential_broker_parts(prefix: str = "credential-broker", mono: bool = False) -> tuple[str, str]:
    if not mono:
        body = "\n".join([
            f"  {TILE_COLOR}",
            '  <circle cx="64" cy="64" r="39" fill="none" stroke="#3a3e45" stroke-width="6"/>',
            '  <path d="M 64 25 A 39 39 0 1 1 25 64" fill="none" stroke="#88c0d0" stroke-width="6" stroke-linecap="round"/>',
            '  <circle cx="52" cy="76" r="12" fill="none" stroke="#ebcb8b" stroke-width="5"/>',
            '  <path d="M61 67 L84 44 M76 52 L83 59 M82 46 L88 52" stroke="#ebcb8b" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>',
        ])
        return "", body

    body = "\n".join([
        f"  {TILE_MONO}",
        '  <circle cx="64" cy="64" r="38" fill="none" stroke="#ffffff" stroke-width="5" opacity="0.3"/>',
        '  <path d="M 64 26 A 38 38 0 1 1 26 64" fill="none" stroke="#ffffff" stroke-width="6.5" stroke-linecap="round"/>',
        '  <circle cx="52" cy="76" r="12" fill="none" stroke="#ffffff" stroke-width="5.5"/>',
        '  <path d="M61 67 L84 44 M76 52 L83 59 M82 46 L88 52" stroke="#ffffff" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>',
    ])
    return "", body


def build_tablet_parts(prefix: str = "tablet", mono: bool = False) -> tuple[str, str]:
    if not mono:
        body = "\n".join([
            f"  {TILE_COLOR}",
            '  <path d="M27 98 V58 A37 37 0 0 1 101 58 V98" fill="none" stroke="#88c0d0" stroke-width="7.5" stroke-linecap="round"/>',
            '  <path d="M21 98 H107" stroke="#4c566a" stroke-width="6" stroke-linecap="round"/>',
            '  <circle cx="64" cy="70" r="19" fill="#ebcb8b"/>',
            '  <circle cx="64" cy="70" r="6.5" fill="#1b1d20"/>',
        ])
        return "", body

    body = "\n".join([
        f"  {TILE_MONO}",
        '  <path d="M27 97 V58 A37 37 0 0 1 101 58 V97" fill="none" stroke="#ffffff" stroke-width="7.5" stroke-linecap="round"/>',
        '  <path d="M21 97 H107" stroke="#ffffff" stroke-width="5.5" stroke-linecap="round"/>',
        '  <circle cx="64" cy="70" r="18.5" fill="#ffffff"/>',
        '  <circle cx="64" cy="70" r="6.5" fill="#000000"/>',
    ])
    return "", body


def build_logbook_parts(prefix: str = "logbook", mono: bool = False) -> tuple[str, str]:
    if not mono:
        body = "\n".join([
            f"  {TILE_COLOR}",
            '  <rect x="50" y="24" width="28" height="48" rx="14" fill="#bf616a"/>',
            '  <path d="M36 60 A28 28 0 0 0 92 60 M64 88 V103 M49 103 H79" fill="none" stroke="#d8dee9" stroke-width="6.5" stroke-linecap="round"/>',
        ])
        return "", body

    body = "\n".join([
        f"  {TILE_MONO}",
        '  <rect x="50" y="24" width="28" height="48" rx="14" fill="#ffffff"/>',
        '  <path d="M36 60 A28 28 0 0 0 92 60 M64 88 V103 M49 103 H79" fill="none" stroke="#ffffff" stroke-width="6.5" stroke-linecap="round"/>',
    ])
    return "", body


def build_layover_parts(prefix: str = "layover", mono: bool = False) -> tuple[str, str]:
    mask_id = f"{prefix}-moon-cut"
    defs = (
        f'    <mask id="{mask_id}">\n'
        '      <rect width="128" height="128" fill="#ffffff"/>\n'
        '      <circle cx="71" cy="41" r="25" fill="#000000"/>\n'
        "    </mask>"
    )
    if not mono:
        body = "\n".join([
            f"  {TILE_COLOR}",
            f'  <circle cx="54" cy="53" r="27" fill="#88c0d0" mask="url(#{mask_id})"/>',
            '  <path d="M22 98 H106 M93 98 V67" stroke="#4c566a" stroke-width="6" stroke-linecap="round"/>',
            '  <circle cx="93" cy="61" r="8.5" fill="#ebcb8b"/>',
        ])
        return defs, body

    # Inside outer mask, keep crescent crisp with clipPath instead of nested black rect overwriting mask background
    clip_id = f"{prefix}-moon-clip"
    defs_mono = (
        f'    <clipPath id="{clip_id}">\n'
        '      <path d="M 42 29 A 27 27 0 1 0 79 65 A 25 25 0 0 1 42 29 Z"/>\n'
        "    </clipPath>"
    )
    # Use explicit path crescent geometry computed geometrically for exact zero-black-leakage in outer <mask>
    # Circle A: (54,53) r=27, Circle B: (71,41) r=25 -> intersections at ~(46.5, 27.1) and ~(80.3, 59.1)
    crescent = "M 46.5 27.1 A 27 27 0 1 0 80.3 59.1 A 25 25 0 0 1 46.5 27.1 Z"
    body = "\n".join([
        f"  {TILE_MONO}",
        f'  <path d="{crescent}" fill="#ffffff"/>',
        '  <path d="M22 98 H106 M93 98 V69" stroke="#ffffff" stroke-width="6" stroke-linecap="round"/>',
        '  <circle cx="93" cy="61" r="8.5" fill="#ffffff"/>',
    ])
    return "", body


def build_daypress_parts(prefix: str = "daypress", mono: bool = False) -> tuple[str, str]:
    if not mono:
        body = "\n".join([
            f"  {TILE_COLOR}",
            '  <path d="M36 96 C26 60 52 24 96 24 C96 68 72 96 36 96 Z" fill="#a3be8c"/>',
            '  <path d="M30 102 C48 84 68 58 92 28" fill="none" stroke="#1b1d20" stroke-width="4.5" stroke-linecap="round"/>',
            '  <path d="M52 76 L46 58 M64 62 L58 44 M64 62 L80 68 M76 48 L88 52" fill="none" stroke="#1b1d20" stroke-width="3.5" stroke-linecap="round"/>',
            '  <circle cx="90" cy="92" r="5" fill="#ebcb8b"/>',
        ])
        return "", body

    body = "\n".join([
        f"  {TILE_MONO}",
        '  <path d="M36 96 C26 60 52 24 96 24 C96 68 72 96 36 96 Z" fill="#ffffff"/>',
        '  <path d="M30 102 C48 84 68 58 92 28" fill="none" stroke="#000000" stroke-width="5" stroke-linecap="round"/>',
        '  <path d="M52 76 L46 58 M64 62 L58 44 M64 62 L80 68 M76 48 L88 52" fill="none" stroke="#000000" stroke-width="4" stroke-linecap="round"/>',
        '  <circle cx="90" cy="92" r="5.5" fill="#ffffff"/>',
    ])
    return "", body


def build_tender_parts(prefix: str = "tender", mono: bool = False) -> tuple[str, str]:
    if not mono:
        body = "\n".join([
            f"  {TILE_COLOR}",
            '  <path d="M 32 88 A 40 40 0 0 1 36 36" fill="none" stroke="#88c0d0" stroke-width="7" stroke-linecap="round"/>',
            '  <path d="M 45 29 A 40 40 0 0 1 83 29" fill="none" stroke="#ebcb8b" stroke-width="7" stroke-linecap="round"/>',
            '  <path d="M 92 36 A 40 40 0 0 1 96 88" fill="none" stroke="#d08770" stroke-width="7" stroke-linecap="round"/>',
            '  <path d="M64 41 L70 59 L88 65 L70 71 L64 89 L58 71 L40 65 L58 59 Z" fill="#ebcb8b"/>',
            '  <circle cx="64" cy="98" r="3.5" fill="#4c566a"/>',
        ])
        return "", body

    body = "\n".join([
        f"  {TILE_MONO}",
        '  <path d="M 32 88 A 40 40 0 0 1 36 36" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round"/>',
        '  <path d="M 45 29 A 40 40 0 0 1 83 29" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round"/>',
        '  <path d="M 92 36 A 40 40 0 0 1 96 88" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round"/>',
        '  <path d="M64 41 L70 59 L88 65 L70 71 L64 89 L58 71 L40 65 L58 59 Z" fill="#ffffff"/>',
        '  <circle cx="64" cy="98" r="3.5" fill="#ffffff"/>',
    ])
    return "", body


def build_timetable_parts(prefix: str = "timetable", mono: bool = False) -> tuple[str, str]:
    if not mono:
        body = "\n".join([
            f"  {TILE_COLOR}",
            '  <circle cx="64" cy="64" r="37" fill="none" stroke="#b48ead" stroke-width="7.5"/>',
            '  <path d="M64 64 V39 M64 64 H83" fill="none" stroke="#d8dee9" stroke-width="6.5" stroke-linecap="round"/>',
            '  <circle cx="64" cy="64" r="5.5" fill="#bf616a"/>',
        ])
        return "", body

    body = "\n".join([
        f"  {TILE_MONO}",
        '  <circle cx="64" cy="64" r="36" fill="none" stroke="#ffffff" stroke-width="7.5"/>',
        '  <path d="M64 64 V39 M64 64 H83" fill="none" stroke="#ffffff" stroke-width="6.5" stroke-linecap="round"/>',
        '  <circle cx="64" cy="64" r="5.5" fill="#ffffff"/>',
        '  <circle cx="64" cy="64" r="2.2" fill="#000000"/>',
    ])
    return "", body


def build_tannoy_parts(prefix: str = "tannoy", mono: bool = False) -> tuple[str, str]:
    if not mono:
        body = "\n".join([
            f"  {TILE_COLOR}",
            '  <rect x="20" y="54" width="18" height="20" rx="4" fill="#88c0d0"/>',
            '  <path d="M36 59 C52 58 60 48 67 34 V94 C60 80 52 70 36 69 Z" fill="#88c0d0"/>',
            '  <ellipse cx="67" cy="64" rx="5.5" ry="30" fill="#88c0d0"/>',
            '  <path d="M83 51 Q91 64 83 77 M95 40 Q108 64 95 88" fill="none" stroke="#ebcb8b" stroke-width="6" stroke-linecap="round"/>',
        ])
        return "", body

    body = "\n".join([
        f"  {TILE_MONO}",
        '  <rect x="20" y="54" width="18" height="20" rx="4" fill="#ffffff"/>',
        '  <path d="M36 59 C52 58 60 48 67 34 V94 C60 80 52 70 36 69 Z" fill="#ffffff"/>',
        '  <ellipse cx="67" cy="64" rx="5.5" ry="30" fill="#ffffff"/>',
        '  <path d="M83 51 Q91 64 83 77 M95 40 Q108 64 95 88" fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round"/>',
    ])
    return "", body


def build_bar_anchor_parts(prefix: str = "bar-anchor", mono: bool = False) -> tuple[str, str]:
    if not mono:
        body = "\n".join([
            f"  {TILE_COLOR}",
            '  <rect x="22" y="23" width="84" height="20" rx="10" fill="#2a2d32" stroke="#4c566a" stroke-width="3"/>',
            '  <circle cx="64" cy="33" r="5" fill="#88c0d0"/>',
            '  <path d="M64 43 V57 M56 50 L64 58 L72 50" fill="none" stroke="#ebcb8b" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>',
            '  <rect x="26" y="61" width="76" height="44" rx="10" fill="#15171a" stroke="#d8dee9" stroke-width="3.5"/>',
            '  <rect x="35" y="71" width="24" height="9" rx="3" fill="#88c0d0"/>',
            '  <rect x="64" y="71" width="29" height="9" rx="3" fill="#3a3e45"/>',
            '  <rect x="35" y="85" width="58" height="9" rx="3" fill="#3a3e45"/>',
        ])
        return "", body

    body = "\n".join([
        f"  {TILE_MONO}",
        '  <rect x="22" y="23" width="84" height="20" rx="10" fill="none" stroke="#ffffff" stroke-width="4"/>',
        '  <circle cx="64" cy="33" r="5" fill="#ffffff"/>',
        '  <path d="M64 43 V57 M56 50 L64 58 L72 50" fill="none" stroke="#ffffff" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>',
        '  <rect x="26" y="62" width="76" height="42" rx="10" fill="none" stroke="#ffffff" stroke-width="4.5"/>',
        '  <rect x="35" y="71" width="24" height="9" rx="3" fill="#ffffff"/>',
        '  <rect x="64" y="71" width="29" height="9" rx="3" fill="#ffffff" opacity="0.4"/>',
        '  <rect x="35" y="85" width="58" height="9" rx="3" fill="#ffffff" opacity="0.4"/>',
    ])
    return "", body


def build_telegraph_parts(prefix: str = "telegraph", mono: bool = False) -> tuple[str, str]:
    # Telegraph key: frost base, pivot, lever and knob, under an amber dot-dash-dot.
    shapes = [
        ('<circle cx="31" cy="37" r="6.5" fill="{m}"/>', "#ebcb8b"),
        ('<rect x="45" y="30.5" width="28" height="13" rx="6.5" fill="{m}"/>', "#ebcb8b"),
        ('<circle cx="87" cy="37" r="6.5" fill="{m}"/>', "#ebcb8b"),
        ('<rect x="20" y="86" width="88" height="15" rx="6" fill="{m}"/>', "#88c0d0"),
        ('<circle cx="42" cy="79" r="8" fill="{m}"/>', "#88c0d0"),
        ('<path d="M42 79 L88 64" fill="none" stroke="{m}" stroke-width="9" stroke-linecap="round"/>', "#88c0d0"),
        ('<ellipse cx="94" cy="61" rx="13" ry="8.5" fill="{m}"/>', "#88c0d0"),
    ]
    tile = TILE_MONO if mono else TILE_COLOR
    body = "\n".join([f"  {tile}"] + [f"  {t.format(m='#ffffff' if mono else c)}" for t, c in shapes])
    return "", body


def build_coupler_parts(prefix: str = "coupler", mono: bool = False) -> tuple[str, str]:
    # Two linked couplings (frost passes over snow at the lower join) above three charge pips.
    if not mono:
        defs = f'    <clipPath id="{prefix}-join"><rect x="50" y="56" width="40" height="24"/></clipPath>'
        body = "\n".join([
            f"  {TILE_COLOR}",
            '  <rect x="19" y="38" width="56" height="30" rx="15" fill="none" stroke="#88c0d0" stroke-width="9"/>',
            '  <rect x="53" y="38" width="56" height="30" rx="15" fill="none" stroke="#d8dee9" stroke-width="9"/>',
            f'  <rect x="19" y="38" width="56" height="30" rx="15" fill="none" stroke="#88c0d0" stroke-width="9" clip-path="url(#{prefix}-join)"/>',
            '  <rect x="30" y="86" width="20" height="12" rx="5" fill="#a3be8c"/>',
            '  <rect x="54" y="86" width="20" height="12" rx="5" fill="#a3be8c"/>',
            '  <rect x="78" y="86" width="20" height="12" rx="5" fill="#4c566a"/>',
        ])
        return defs, body
    body = "\n".join([
        f"  {TILE_MONO}",
        '  <rect x="19" y="38" width="56" height="30" rx="15" fill="none" stroke="#ffffff" stroke-width="9"/>',
        '  <rect x="53" y="38" width="56" height="30" rx="15" fill="none" stroke="#ffffff" stroke-width="9"/>',
        '  <rect x="30" y="86" width="20" height="12" rx="5" fill="#ffffff"/>',
        '  <rect x="54" y="86" width="20" height="12" rx="5" fill="#ffffff"/>',
        '  <rect x="78" y="86" width="20" height="12" rx="5" fill="#ffffff" opacity="0.4"/>',
    ])
    return "", body


def build_points_parts(prefix: str = "points", mono: bool = False) -> tuple[str, str]:
    # A set of points: a steel straight road, a frost diverging road and an amber points lamp.
    def c(color: str) -> str:
        return "#ffffff" if mono else color
    steel = ' opacity="0.45"' if mono else ""
    body = "\n".join([
        f"  {TILE_MONO if mono else TILE_COLOR}",
        f'  <path d="M36 52 V70" stroke="{c("#4c566a")}" stroke-width="4.5" stroke-linecap="round"{steel}/>',
        f'  <circle cx="36" cy="40" r="10" fill="{c("#ebcb8b")}"/>',
        f'  <path d="M20 88 H106" stroke="{c("#4c566a")}" stroke-width="10" stroke-linecap="round"{steel}/>',
        f'  <path d="M20 88 H46 C68 88 76 46 106 44" fill="none" stroke="{c("#88c0d0")}" stroke-width="10" stroke-linecap="round"/>',
        f'  <circle cx="106" cy="44" r="8" fill="{c("#88c0d0")}"/>',
    ])
    return "", body


def build_lineside_parts(prefix: str = "lineside", mono: bool = False) -> tuple[str, str]:
    # Viewfinder crop corners around an amber lamp above a frost rail.
    def c(color: str) -> str:
        return "#ffffff" if mono else color
    body = "\n".join([
        f"  {TILE_MONO if mono else TILE_COLOR}",
        f'  <g fill="none" stroke="{c("#88c0d0")}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round">',
        '    <path d="M27 46 V31 Q27 27 31 27 H46"/>',
        '    <path d="M82 27 H97 Q101 27 101 31 V46"/>',
        '    <path d="M27 82 V97 Q27 101 31 101 H46"/>',
        '    <path d="M101 82 V97 Q101 101 97 101 H82"/>',
        '  </g>',
        f'  <circle cx="64" cy="56" r="13" fill="{c("#ebcb8b")}"/>',
        f'  <rect x="40" y="79" width="48" height="8" rx="4" fill="{c("#88c0d0")}"/>',
    ])
    return "", body


def build_concourse_parts(prefix: str = "concourse", mono: bool = False) -> tuple[str, str]:
    # A station hall: a solid snow roof over three doorways, each in its own color. The gaps and
    # feet sit on multiples of 8, so they land on whole pixels at 16px.
    def c(color: str) -> str:
        return "#ffffff" if mono else color
    body = "\n".join([
        f"  {TILE_MONO if mono else TILE_COLOR}",
        f'  <path d="M16 56 A48 36 0 0 1 112 56 Z" fill="{c("#d8dee9")}"/>',
        f'  <path d="M16 104 V76 A12 12 0 0 1 40 76 V104 Z" fill="{c("#88c0d0")}"/>',
        f'  <path d="M48 104 V80 A16 16 0 0 1 80 80 V104 Z" fill="{c("#ebcb8b")}"/>',
        f'  <path d="M88 104 V76 A12 12 0 0 1 112 76 V104 Z" fill="{c("#b48ead")}"/>',
    ])
    return "", body


def build_gantry_parts(prefix: str = "gantry", mono: bool = False) -> tuple[str, str]:
    # Railway signal gantry truss: steel masts and girder holding three hanging
    # signal pods (frost, amber, sage) snapped to multiples of 8 for 16px legibility.
    def c(color: str) -> str:
        return "#ffffff" if mono else color

    body = "\n".join([
        f"  {TILE_MONO if mono else TILE_COLOR}",
        f'  <rect x="20" y="32" width="12" height="72" rx="4" fill="{c("#4c566a")}"/>',
        f'  <rect x="96" y="32" width="12" height="72" rx="4" fill="{c("#4c566a")}"/>',
        f'  <rect x="16" y="32" width="96" height="14" rx="5" fill="{c("#d8dee9")}"/>',
        f'  <line x1="40" y1="46" x2="40" y2="62" stroke="{c("#88c0d0")}" stroke-width="4" stroke-linecap="round"/>',
        f'  <line x1="64" y1="46" x2="64" y2="62" stroke="{c("#ebcb8b")}" stroke-width="4" stroke-linecap="round"/>',
        f'  <line x1="88" y1="46" x2="88" y2="62" stroke="{c("#a3be8c")}" stroke-width="4" stroke-linecap="round"/>',
        f'  <rect x="28" y="60" width="24" height="30" rx="12" fill="{c("#15171a") if not mono else "#000000"}" stroke="{c("#4c566a")}" stroke-width="3"/>',
        f'  <rect x="52" y="60" width="24" height="30" rx="12" fill="{c("#15171a") if not mono else "#000000"}" stroke="{c("#4c566a")}" stroke-width="3"/>',
        f'  <rect x="76" y="60" width="24" height="30" rx="12" fill="{c("#15171a") if not mono else "#000000"}" stroke="{c("#4c566a")}" stroke-width="3"/>',
        f'  <circle cx="40" cy="75" r="7" fill="{c("#88c0d0")}"/>',
        f'  <circle cx="64" cy="75" r="7" fill="{c("#ebcb8b")}"/>',
        f'  <circle cx="88" cy="75" r="7" fill="{c("#a3be8c")}"/>',
    ])
    return "", body


def build_depot_parts(prefix: str = "depot", mono: bool = False) -> tuple[str, str]:
    # Suite CLI workbench console: three health lamps in the top bezel, bold
    # prompt chevron + cursor, and a 4-theme palette rail on the right.
    def c(color: str) -> str:
        return "#ffffff" if mono else color

    chassis_fill = "none" if mono else "#15171a"
    chassis_stroke = "#ffffff" if mono else "#4c566a"
    chassis_sw = "4.5" if mono else "4"
    body = "\n".join([
        f'  {TILE_MONO if mono else TILE_COLOR}',
        f'  <rect x="20" y="24" width="88" height="80" rx="12" fill="{chassis_fill}" stroke="{chassis_stroke}" stroke-width="{chassis_sw}"/>',
        f'  <line x1="20" y1="44" x2="108" y2="44" stroke="{chassis_stroke}" stroke-width="3.5"/>',
        f'  <circle cx="34" cy="34" r="4.5" fill="{c("#a3be8c")}"/>',
        f'  <circle cx="48" cy="34" r="4.5" fill="{c("#ebcb8b")}"/>',
        f'  <circle cx="62" cy="34" r="4.5" fill="{c("#88c0d0")}"/>',
        f'  <path d="M34 58 L50 72 L34 86" fill="none" stroke="{c("#88c0d0")}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
        f'  <line x1="56" y1="86" x2="74" y2="86" stroke="{c("#d8dee9")}" stroke-width="8" stroke-linecap="round"/>',
        f'  <rect x="86" y="52" width="12" height="8" rx="3" fill="{c("#88c0d0")}"/>',
        f'  <rect x="86" y="63" width="12" height="8" rx="3" fill="{c("#ebcb8b")}"/>',
        f'  <rect x="86" y="74" width="12" height="8" rx="3" fill="{c("#d08770")}"/>',
        f'  <rect x="86" y="85" width="12" height="8" rx="3" fill="{c("#b48ead")}"/>',
    ])
    return "", body


def build_herokit_parts(prefix: str = "herokit", mono: bool = False) -> tuple[str, str]:
    # 16:9 storyboard viewport frame with a frost bar strip on top, miniature
    # anchored drawer card, and amber play triangle.
    def c(color: str) -> str:
        return "#ffffff" if mono else color

    frame_fill = "none" if mono else "#15171a"
    frame_stroke = "#ffffff" if mono else "#4c566a"
    sw = "4.5" if mono else "4"
    body = "\n".join([
        f'  {TILE_MONO if mono else TILE_COLOR}',
        f'  <rect x="18" y="28" width="92" height="72" rx="10" fill="{frame_fill}" stroke="{frame_stroke}" stroke-width="{sw}"/>',
        f'  <rect x="24" y="34" width="80" height="12" rx="6" fill="{c("#2a2d32") if not mono else "none"}" stroke="{c("#88c0d0")}" stroke-width="2.5"/>',
        f'  <circle cx="34" cy="40" r="3" fill="{c("#a3be8c")}"/>',
        f'  <circle cx="44" cy="40" r="3" fill="{c("#ebcb8b")}"/>',
        f'  <circle cx="54" cy="40" r="3" fill="{c("#88c0d0")}"/>',
        f'  <rect x="26" y="54" width="38" height="36" rx="6" fill="{c("#1e2024") if not mono else "none"}" stroke="{c("#d8dee9")}" stroke-width="3"/>',
        f'  <rect x="32" y="61" width="26" height="6" rx="2" fill="{c("#88c0d0")}"/>',
        f'  <rect x="32" y="72" width="18" height="6" rx="2" fill="{c("#4c566a")}"/>',
        f'  <polygon points="75,56 75,88 99,72" fill="{c("#ebcb8b")}" stroke="{c("#ebcb8b")}" stroke-width="2" stroke-linejoin="round"/>',
    ])
    return "", body


def build_freight_parts(prefix: str = "freight", mono: bool = False) -> tuple[str, str]:
    # Ribbed freight boxcar with frost sliding door, amber seal pip, and steel bogie wheels.
    def c(color: str) -> str:
        return "#ffffff" if mono else color

    car_fill = "none" if mono else "#15171a"
    car_stroke = "#ffffff" if mono else "#4c566a"
    rib_col = "#ffffff" if mono else "#2a2d32"
    sw = "4.5" if mono else "4"
    body = "\n".join([
        f'  {TILE_MONO if mono else TILE_COLOR}',
        f'  <rect x="18" y="34" width="92" height="50" rx="8" fill="{car_fill}" stroke="{car_stroke}" stroke-width="{sw}"/>',
        f'  <line x1="32" y1="38" x2="32" y2="80" stroke="{rib_col}" stroke-width="3.5"/>',
        f'  <line x1="42" y1="38" x2="42" y2="80" stroke="{rib_col}" stroke-width="3.5"/>',
        f'  <line x1="86" y1="38" x2="86" y2="80" stroke="{rib_col}" stroke-width="3.5"/>',
        f'  <line x1="96" y1="38" x2="96" y2="80" stroke="{rib_col}" stroke-width="3.5"/>',
        f'  <rect x="49" y="39" width="30" height="40" rx="4" fill="{c("#88c0d0") if not mono else "none"}" stroke="{c("#88c0d0")}" stroke-width="3"/>',
        f'  <circle cx="71" cy="60" r="4" fill="{c("#ebcb8b")}"/>',
        f'  <line x1="22" y1="88" x2="106" y2="88" stroke="{c("#d8dee9")}" stroke-width="4" stroke-linecap="round"/>',
        f'  <circle cx="38" cy="95" r="7" fill="{car_fill}" stroke="{c("#d8dee9")}" stroke-width="3.5"/>',
        f'  <circle cx="90" cy="95" r="7" fill="{car_fill}" stroke="{c("#d8dee9")}" stroke-width="3.5"/>',
    ])
    return "", body


def build_roadbed_parts(prefix: str = "roadbed", mono: bool = False) -> tuple[str, str]:
    c = (lambda _: "#ffffff") if mono else (lambda hx: hx)
    tile = TILE_MONO if mono else TILE_COLOR
    fill_well = "none" if mono else "#15171a"
    tie_col = c("#4c566a") if not mono else "#ffffff"
    body = "\n".join([
        f"  {tile}",
        f'  <polygon points="18,104 34,64 94,64 110,104" fill="{fill_well}" stroke="{c("#4c566a")}" stroke-width="3" stroke-linejoin="round"/>',
        f'  <line x1="34" y1="73" x2="94" y2="73" stroke="{tie_col}" stroke-width="4" stroke-linecap="round"/>',
        f'  <line x1="29" y1="84" x2="99" y2="84" stroke="{tie_col}" stroke-width="4.5" stroke-linecap="round"/>',
        f'  <line x1="24" y1="96" x2="104" y2="96" stroke="{tie_col}" stroke-width="5" stroke-linecap="round"/>',
        f'  <line x1="46" y1="64" x2="32" y2="104" stroke="{c("#88c0d0")}" stroke-width="5.5" stroke-linecap="round"/>',
        f'  <line x1="82" y1="64" x2="96" y2="104" stroke="{c("#88c0d0")}" stroke-width="5.5" stroke-linecap="round"/>',
        f'  <rect x="24" y="24" width="80" height="34" rx="7" fill="{fill_well}" stroke="{c("#d8dee9")}" stroke-width="4"/>',
        f'  <line x1="56" y1="24" x2="56" y2="58" stroke="{c("#88c0d0")}" stroke-width="3"/>',
        f'  <line x1="84" y1="24" x2="84" y2="58" stroke="{tie_col}" stroke-width="3"/>',
        f'  <circle cx="40" cy="41" r="6" fill="{c("#ebcb8b")}"/>',
        f'  <circle cx="70" cy="41" r="4.5" fill="{c("#a3be8c")}"/>',
        f'  <circle cx="94" cy="41" r="4" fill="{c("#88c0d0")}"/>',
    ])
    return "", body


BUILDERS = {
    "lamproom": build_lamproom_parts,
    "roundhouse": build_roundhouse_parts,
    "switchyard": build_switchyard_parts,
    "waybill": build_waybill_parts,
    "credential-broker": build_credential_broker_parts,
    "tablet": build_tablet_parts,
    "logbook": build_logbook_parts,
    "layover": build_layover_parts,
    "daypress": build_daypress_parts,
    "tender": build_tender_parts,
    "timetable": build_timetable_parts,
    "tannoy": build_tannoy_parts,
    "bar-anchor": build_bar_anchor_parts,
    "telegraph": build_telegraph_parts,
    "coupler": build_coupler_parts,
    "points": build_points_parts,
    "lineside": build_lineside_parts,
    "concourse": build_concourse_parts,
    "gantry": build_gantry_parts,
    "depot": build_depot_parts,
    "herokit": build_herokit_parts,
    "freight": build_freight_parts,
    "roadbed": build_roadbed_parts,
}


def build_mono_svg(slug: str, color: str) -> str:
    defs, mask_body = BUILDERS[slug](prefix=f"{slug}-m", mono=True)
    mask_id = f"{slug}-mask"
    defs_inner = f"{defs}\n" if defs else ""
    full_defs = (
        f"{defs_inner}"
        f'    <mask id="{mask_id}" maskUnits="userSpaceOnUse" x="0" y="0" width="128" height="128">\n'
        '      <rect x="0" y="0" width="128" height="128" fill="#000000"/>\n'
        f"{mask_body}\n"
        "    </mask>"
    )
    rect = f'  <rect x="0" y="0" width="128" height="128" fill="{color}" mask="url(#{mask_id})"/>'
    return svg_wrap(rect, defs=full_defs)


def strip_png(path: Path) -> None:
    subprocess.run(
        ["magick", str(path), "-strip", "-define", "png:exclude-chunk=date,time", str(path)],
        check=True,
    )


def build_marks() -> dict[str, tuple[str, str]]:
    """Build canonical SVGs, mono SVGs, PNG icons, 512px avatars, and favicons."""
    canonical_parts: dict[str, tuple[str, str]] = {}
    for slug, builder in BUILDERS.items():
        out_dir = MARKS_DIR / slug
        out_dir.mkdir(parents=True, exist_ok=True)

        defs, body = builder(prefix=slug, mono=False)
        canonical_parts[slug] = (defs, body)
        mark_svg = out_dir / "mark.svg"
        mark_svg.write_text(svg_wrap(body, defs=defs))

        (out_dir / "mark-mono-light.svg").write_text(build_mono_svg(slug, "#eceeed"))
        (out_dir / "mark-mono-dark.svg").write_text(build_mono_svg(slug, "#2e3440"))

        icon_256 = out_dir / "icon-256.png"
        icon_64 = out_dir / "icon-64.png"
        subprocess.run(["rsvg-convert", "-w", "256", "-h", "256", str(mark_svg), "-o", str(icon_256)], check=True)
        subprocess.run(["rsvg-convert", "-w", "64", "-h", "64", str(mark_svg), "-o", str(icon_64)], check=True)
        strip_png(icon_256)
        strip_png(icon_64)

        # 512x512 avatar: 392x392 centered mark (~12% margin) on #15171a dark well
        with tempfile.NamedTemporaryFile(suffix=".png") as tmp:
            subprocess.run(["rsvg-convert", "-w", "392", "-h", "392", str(mark_svg), "-o", tmp.name], check=True)
            subprocess.run(
                [
                    "magick",
                    "-size", "512x512",
                    "xc:#15171a",
                    tmp.name,
                    "-gravity", "center",
                    "-composite",
                    "-strip",
                    "-define", "png:exclude-chunk=date,time",
                    str(out_dir / "avatar-512.png"),
                ],
                check=True,
            )

        subprocess.run(
            [
                "magick",
                "-background", "none",
                str(icon_256),
                "-define", "icon:auto-resize=48,32,16",
                str(out_dir / "favicon.ico"),
            ],
            check=True,
        )
    return canonical_parts


class FontShaper:
    """Shape UTF-8 text into crisp SVG <path> outlines using HarfBuzz + fontTools."""

    def __init__(self, ttf_path: Path):
        self.tt = TTFont(str(ttf_path))
        self.glyph_set = self.tt.getGlyphSet()
        self.upm = self.tt["head"].unitsPerEm
        blob = hb.blob_create_from_file(str(ttf_path))
        face = hb.face_create(blob, 0)
        self.hb_font = hb.font_create(face)

    def render_runs(
        self,
        runs: list[tuple["FontShaper", str, float]],
        x_start: float,
        baseline_y: float,
        font_size: float,
        fill: str,
        letter_spacing: float = 0.0,
    ) -> tuple[str, float]:
        paths: list[str] = []
        cursor_x = x_start
        for shaper, text, tracking_extra in runs:
            scale = font_size / shaper.upm
            buf = hb.buffer_create()
            raw = text.encode("utf-8")
            hb.buffer_add_utf8(buf, raw, 0, len(raw))
            hb.buffer_guess_segment_properties(buf)
            hb.shape(shaper.hb_font, buf, [])
            infos = hb.buffer_get_glyph_infos(buf)
            poss = hb.buffer_get_glyph_positions(buf)
            for idx, (info, pos) in enumerate(zip(infos, poss)):
                gname = shaper.tt.getGlyphName(info.codepoint)
                gx = cursor_x + pos.x_offset * scale
                gy = baseline_y - pos.y_offset * scale
                pen = SVGPathPen(shaper.glyph_set)
                tpen = TransformPen(pen, (scale, 0, 0, -scale, gx, gy))
                shaper.glyph_set[gname].draw(tpen)
                d = pen.getCommands()
                if d:
                    paths.append(f'  <path d="{d}" fill="{fill}"/>')
                cursor_x += pos.x_advance * scale
                if idx + 1 < len(infos):
                    cursor_x += letter_spacing + tracking_extra
        return "\n".join(paths), cursor_x


def prepare_shapers(tmp_dir: Path) -> dict[str, FontShaper]:
    def decompress_font(woff2_name: str) -> Path:
        copy_path = tmp_dir / woff2_name
        copy_path.write_bytes((FONTS_DIR / woff2_name).read_bytes())
        subprocess.run(["woff2_decompress", str(copy_path)], check=True, stdout=subprocess.DEVNULL)
        return copy_path.with_suffix(".ttf")

    sans_semi_ttf = decompress_font("ibm-plex-sans-latin-600-normal.woff2")
    mono_ttf = decompress_font("ibm-plex-mono-latin-400-normal.woff2")
    return {
        "sans": FontShaper(sans_semi_ttf),
        "mono": FontShaper(mono_ttf),
    }


def scope_svg_parts(slug: str, canonical_parts: dict[str, tuple[str, str]], tag: str) -> tuple[str, str]:
    defs, body = canonical_parts[slug]
    if not defs:
        return "", body
    ids = re.findall(r'id="([^"]+)"', defs)
    scoped_defs = defs
    scoped_body = body
    for old_id in ids:
        new_id = f"{tag}-{old_id}"
        scoped_defs = scoped_defs.replace(f'id="{old_id}"', f'id="{new_id}"')
        scoped_body = scoped_body.replace(f"url(#{old_id})", f"url(#{new_id})")
    return scoped_defs, scoped_body


def inline_mark(slug: str, canonical_parts: dict[str, tuple[str, str]], tag: str, size: int) -> str:
    scoped_defs, scoped_body = scope_svg_parts(slug, canonical_parts, tag)
    defs_block = f"<defs>{scoped_defs}</defs>" if scoped_defs else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" width="{size}" height="{size}">'
        f"{defs_block}{scoped_body}</svg>"
    )


def build_lockups(
    entries: list[dict],
    canonical_parts: dict[str, tuple[str, str]],
    shapers: dict[str, FontShaper],
) -> None:
    LOCKUPS_DIR.mkdir(parents=True, exist_ok=True)
    themes = {
        "dark": ("#eceeed", "#9ea6b2"),
        "light": ("#2e3440", "#4c566a"),
    }

    for entry in entries:
        if not entry.get("hasMark"):
            continue
        slug = entry["slug"]
        title = entry["name"]
        subline = f"{entry['code']} · {entry['lockupSub']}"
        title_size = 40.0 if len(title) >= 11 else 44.0

        for theme, (fg, dim) in themes.items():
            scoped_defs, scoped_body = scope_svg_parts(slug, canonical_parts, f"lk-{slug}-{theme}")
            mark_group = f'  <g transform="translate(10, 14) scale(0.71875)">\n{scoped_body}\n  </g>'
            title_paths, title_end = shapers["sans"].render_runs(
                [(shapers["sans"], title, 0.0)],
                x_start=122.0,
                baseline_y=62.0,
                font_size=title_size,
                fill=fg,
            )
            sub_paths, sub_end = shapers["mono"].render_runs(
                [(shapers["mono"], subline, 0.9)],
                x_start=124.0,
                baseline_y=90.0,
                font_size=12.5,
                fill=dim,
            )
            assert title_end <= 622.0, f"{slug} lockup title overflow: {title_end}"
            assert sub_end <= 622.0, f"{slug} lockup sub overflow: {sub_end}"

            content_left = 10.0
            content_right = max(title_end, sub_end)
            content_w = content_right - content_left
            dx = max(0.0, round((640.0 - content_w) / 2.0 - content_left, 2))
            centered_group = f'  <g transform="translate({dx}, 0)">\n{mark_group}\n{title_paths}\n{sub_paths}\n  </g>'

            svg_out = LOCKUPS_DIR / f"{slug}-{theme}.svg"
            svg_out.write_text(
                svg_wrap(
                    centered_group,
                    defs=scoped_defs,
                    viewbox="0 0 640 120",
                    width=640,
                    height=120,
                )
            )
            png_out = LOCKUPS_DIR / f"{slug}-{theme}.png"
            subprocess.run(["rsvg-convert", "-w", "1280", "-h", "240", str(svg_out), "-o", str(png_out)], check=True)
            strip_png(png_out)


def font_face_css() -> str:
    rules = [
        ("IBM Plex Sans", "normal", "400", "ibm-plex-sans-latin-400-normal.woff2"),
        ("IBM Plex Sans", "italic", "400", "ibm-plex-sans-latin-400-italic.woff2"),
        ("IBM Plex Sans", "normal", "500", "ibm-plex-sans-latin-500-normal.woff2"),
        ("IBM Plex Sans", "normal", "600 700", "ibm-plex-sans-latin-600-normal.woff2"),
        ("IBM Plex Mono", "normal", "400", "ibm-plex-mono-latin-400-normal.woff2"),
    ]
    out: list[str] = []
    for family, style, weight, fname in rules:
        b64 = base64.b64encode((FONTS_DIR / fname).read_bytes()).decode("ascii")
        out.append(
            f'@font-face {{ font-family: "{family}"; font-style: {style}; font-weight: {weight}; '
            f'src: url("data:font/woff2;base64,{b64}") format("woff2"); }}'
        )
    return "\n".join(out)


def chrome_render(html: str, width: int, height: int, out_png: Path, tmp_dir: Path) -> None:
    html_path = tmp_dir / f"render_{out_png.stem}.html"
    html_path.write_text(html)
    subprocess.run(
        [
            "/usr/bin/google-chrome-stable",
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--hide-scrollbars",
            "--force-device-scale-factor=1",
            f"--window-size={width},{height}",
            f"--screenshot={out_png}",
            html_path.as_uri(),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    strip_png(out_png)


def hex_to_rgba(hx: str, alpha: float) -> str:
    hx = hx.lstrip("#")
    r, g, b = int(hx[0:2], 16), int(hx[2:4], 16), int(hx[4:6], 16)
    return f"rgba({r}, {g}, {b}, {alpha})"


def render_mini_bar(entry: dict) -> str:
    suite_colors = [
        "#a3be8c", "#ebcb8b", "#ebcb8b", "#88c0d0", "#88c0d0",
        "#bf616a", "#88c0d0", "#a3be8c", "#d08770", "#b48ead", "#88c0d0",
        "#88c0d0", "#a3be8c", "#88c0d0", "#88c0d0", "#a3be8c", "#88c0d0",
    ]
    idx = entry.get("lampIndex")
    slug = entry["slug"]
    dots: list[str] = []
    for i in range(len(suite_colors)):
        if idx is None and slug in ("lamproom", "brand", "gantry", "depot", "roadbed"):
            c = suite_colors[i]
            dots.append(f'<span class="dot" style="background:{c};box-shadow:0 0 10px {hex_to_rgba(c, 0.45)}"></span>')
        elif idx == i:
            c = entry["lampColor"]
            dots.append(f'<span class="dot dot-on" style="background:{c};box-shadow:0 0 0 5px {hex_to_rgba(c, 0.22)}, 0 0 14px {hex_to_rgba(c, 0.65)}"></span>')
        else:
            dots.append('<span class="dot dot-dim"></span>')

    pill_cls = "mini-bar mini-bar-anchor" if slug in ("bar-anchor", "gantry") else "mini-bar"
    anchor_tick = '<span class="anchor-arrow"></span>' if slug == "bar-anchor" else ""
    return f'<div class="bar-wrap"><div class="{pill_cls}">{"".join(dots)}</div>{anchor_tick}</div>'


def build_headers_and_social(entries: list[dict], canonical_parts: dict[str, tuple[str, str]], tmp_dir: Path) -> None:
    HEADERS_DIR.mkdir(parents=True, exist_ok=True)
    SOCIAL_DIR.mkdir(parents=True, exist_ok=True)
    fonts_css = font_face_css()

    header_themes = {
        "dark": {
            "bg": "#15171a",
            "card": "#1b1d20",
            "line": "#2a2d32",
            "grid": "rgba(76, 86, 106, 0.16)",
            "fg": "#eceeed",
            "dim": "#9ea6b2",
            "faint": "#8a919c",
            "pillBg": "#15171a",
        },
        "light": {
            "bg": "#eceff4",
            "card": "#e5e9f0",
            "line": "#c4ccd9",
            "grid": "rgba(76, 86, 106, 0.12)",
            "fg": "#2e3440",
            "dim": "#4c566a",
            "faint": "#5e677a",
            "pillBg": "#eceff4",
        },
    }

    suite_app_slugs = [
        "lamproom", "roundhouse", "switchyard", "waybill", "credential-broker",
        "tablet", "logbook", "layover", "daypress",
        "tender", "timetable", "tannoy", "bar-anchor", "telegraph", "coupler", "points", "lineside",
        "concourse",
        "gantry",
        "depot",
        "herokit",
        "freight",
        "roadbed",
    ]

    for entry in entries:
        slug = entry["slug"]
        bars_html = "".join(f'<span class="bar" style="background:{c}"></span>' for c in entry["bars"])

        # 1. README Header (1200x280) dark & light
        for theme, pal in header_themes.items():
            if slug == "brand":
                visual_html = (
                    '<div class="quad-cluster">'
                    + inline_mark("lamproom", canonical_parts, f"hdr-{slug}-{theme}-1", 68)
                    + inline_mark("switchyard", canonical_parts, f"hdr-{slug}-{theme}-2", 68)
                    + inline_mark("roundhouse", canonical_parts, f"hdr-{slug}-{theme}-3", 68)
                    + inline_mark("waybill", canonical_parts, f"hdr-{slug}-{theme}-4", 68)
                    + "</div>"
                )
            else:
                visual_html = inline_mark(slug, canonical_parts, f"hdr-{slug}-{theme}", 148)

            title_fs = 48 if len(entry["name"]) >= 12 else 52
            html = f"""<!doctype html>
<html><head><meta charset="utf-8"><style>
{fonts_css}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{
  width: 1200px; height: 280px; overflow: hidden;
  background: {pal['bg']}; color: {pal['fg']};
  font-family: "IBM Plex Sans", sans-serif;
  -webkit-font-smoothing: antialiased;
}}
.frame {{
  width: 1200px; height: 280px;
  padding: 18px;
  display: flex;
}}
.card {{
  position: relative;
  width: 100%; height: 100%;
  border: 1px solid {pal['line']};
  border-radius: 14px;
  background: {pal['card']};
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 38px;
  overflow: hidden;
}}
.grid-band {{
  position: absolute;
  right: 0; top: 0; bottom: 0; width: 320px;
  background-image:
    linear-gradient(to right, {pal['grid']} 1px, transparent 1px),
    linear-gradient(to bottom, {pal['grid']} 1px, transparent 1px);
  background-size: 28px 28px;
  border-left: 1px solid {pal['line']};
  pointer-events: none;
}}
.left {{
  position: relative; z-index: 2;
  display: flex; align-items: center; gap: 28px;
}}
.quad-cluster {{
  display: grid; grid-template-columns: repeat(2, 68px); gap: 8px;
}}
.copy {{
  display: flex; flex-direction: column; gap: 7px;
}}
.title {{
  font-weight: 600;
  font-size: {title_fs}px;
  line-height: 1.05;
  letter-spacing: -0.015em;
}}
.sub {{
  font-size: 18.5px;
  color: {pal['dim']};
  max-width: 580px;
  line-height: 1.3;
}}
.right {{
  position: relative; z-index: 2;
  display: flex; flex-direction: column; align-items: flex-end; gap: 10px;
}}
.cat {{
  font-family: "IBM Plex Mono", monospace;
  font-size: 12.5px;
  letter-spacing: 0.09em;
  color: {pal['fg']};
  padding: 6px 12px;
  border: 1px solid {pal['line']};
  border-radius: 999px;
  background: {pal['pillBg']};
}}
.bars {{ display: flex; gap: 6px; }}
.bar {{ width: 26px; height: 5px; border-radius: 3px; }}
.repo {{
  font-family: "IBM Plex Mono", monospace;
  font-size: 12px;
  color: {pal['faint']};
}}
</style></head>
<body>
<div class="frame">
  <div class="card">
    <div class="grid-band"></div>
    <div class="left">
      {visual_html}
      <div class="copy">
        <div class="title">{entry['name']}</div>
        <div class="sub">{entry['headerSub']}</div>
      </div>
    </div>
    <div class="right">
      <div class="cat">CAT. {entry['code']}</div>
      <div class="bars">{bars_html}</div>
      <div class="repo">{entry['repo']}</div>
    </div>
  </div>
</div>
</body></html>"""
            chrome_render(html, 1200, 280, HEADERS_DIR / f"{slug}-{theme}.png", tmp_dir)

        # 2. Style 1 Signal Plate Social Card (1280x640)
        if slug == "brand":
            soc_visual = (
                '<div class="suite-wall">'
                + "".join(inline_mark(s, canonical_parts, f"soc-brand-{i}", 58) for i, s in enumerate(suite_app_slugs))
                + "</div>"
            )
        else:
            soc_visual = inline_mark(slug, canonical_parts, f"soc-{slug}", 290)

        glow_soft = hex_to_rgba(entry["glow"], 0.19)
        glow_mid = hex_to_rgba("#88c0d0", 0.06)
        s_title_fs = 60 if len(entry["name"]) >= 12 else 68
        mini_bar_html = render_mini_bar(entry)

        soc_html = f"""<!doctype html>
<html><head><meta charset="utf-8"><style>
{fonts_css}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{
  width: 1280px; height: 640px; overflow: hidden;
  background: #15171a; color: #eceeed;
  font-family: "IBM Plex Sans", sans-serif;
  -webkit-font-smoothing: antialiased;
}}
.canvas {{
  width: 1280px; height: 640px;
  padding: 28px;
  background: #15171a;
}}
.plate {{
  position: relative;
  width: 100%; height: 100%;
  background: #181a1e;
  border: 1px solid #2a2d32;
  border-radius: 18px;
  display: grid;
  grid-template-columns: 1.25fr 0.95fr;
  overflow: hidden;
}}
.left {{
  padding: 40px 44px 36px 48px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  border-right: 1px solid #262a31;
  position: relative;
  z-index: 2;
}}
.top-meta {{
  display: flex; align-items: center; justify-content: space-between;
}}
.cat-pill {{
  font-family: "IBM Plex Mono", monospace;
  font-size: 13px;
  letter-spacing: 0.1em;
  color: #9ea6b2;
  background: #1b1d20;
  border: 1px solid #3a3e45;
  padding: 7px 14px;
  border-radius: 999px;
}}
.hero-copy {{
  display: flex; flex-direction: column; gap: 16px;
}}
.s-bars {{ display: flex; gap: 8px; }}
.bar {{ width: 40px; height: 6px; border-radius: 3px; }}
.s-title {{
  font-weight: 600;
  font-size: {s_title_fs}px;
  line-height: 1.02;
  letter-spacing: -0.02em;
  color: #eceeed;
}}
.s-sub {{
  font-size: 24px;
  line-height: 1.35;
  color: #c5c8c6;
  max-width: 28ch;
}}
.bar-wrap {{
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  gap: 8px;
  margin-top: 6px;
}}
.mini-bar {{
  display: inline-flex;
  align-items: center;
  gap: 15px;
  padding: 12px 18px;
  background: #1e2024;
  border: 1.5px solid #41464e;
  border-radius: 999px;
}}
.mini-bar-anchor {{
  border-color: #88c0d0;
  box-shadow: 0 0 18px rgba(136, 192, 208, 0.22);
}}
.anchor-arrow {{
  margin-left: 112px;
  width: 0; height: 0;
  border-left: 7px solid transparent;
  border-right: 7px solid transparent;
  border-top: 8px solid #88c0d0;
}}
.dot {{
  width: 12px; height: 12px;
  border-radius: 50%;
  display: block;
}}
.dot-dim {{
  background: #4c566a;
  opacity: 0.72;
}}
.dot-on {{
  width: 14px; height: 14px;
}}
.foot-meta {{
  display: flex; align-items: center; justify-content: space-between;
  font-family: "IBM Plex Mono", monospace;
  font-size: 13.5px;
}}
.foot-repo {{ color: #8a919c; }}
.foot-tech {{ color: #88c0d0; letter-spacing: 0.06em; }}
.right {{
  position: relative;
  display: grid;
  place-items: center;
  background-color: #15171a;
  background-image:
    radial-gradient(circle at 50% 50%, {glow_soft} 0%, {glow_mid} 45%, transparent 72%),
    linear-gradient(to right, #202329 1px, transparent 1px),
    linear-gradient(to bottom, #202329 1px, transparent 1px);
  background-size: 100% 100%, 32px 32px, 32px 32px;
  overflow: hidden;
}}
.mark-wrap {{
  position: relative;
  z-index: 2;
  display: grid;
  place-items: center;
}}
.suite-wall {{
  display: grid;
  grid-template-columns: repeat(7, 58px);
  gap: 10px;
}}
</style></head>
<body>
<div class="canvas">
  <div class="plate">
    <div class="left">
      <div class="top-meta">
        <span class="cat-pill">LAMPROOM · {entry['code']}</span>
      </div>
      <div class="hero-copy">
        <div class="s-bars">{bars_html}</div>
        <div class="s-title">{entry['name']}</div>
        <div class="s-sub">{entry['socialSub']}</div>
        {mini_bar_html}
      </div>
      <div class="foot-meta">
        <span class="foot-repo">{entry['repo']}</span>
        <span class="foot-tech">{entry['tech']}</span>
      </div>
    </div>
    <div class="right">
      <div class="mark-wrap">{soc_visual}</div>
    </div>
  </div>
</div>
</body></html>"""
        chrome_render(soc_html, 1280, 640, SOCIAL_DIR / f"{slug}.png", tmp_dir)


def main() -> int:
    catalog = json.loads(CATALOG_PATH.read_text())
    entries = catalog["entries"]

    canonical_parts = build_marks()
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        shapers = prepare_shapers(tmp_dir)
        build_lockups(entries, canonical_parts, shapers)
        build_headers_and_social(entries, canonical_parts, tmp_dir)

    print(f"build OK: {len(canonical_parts)} marks, {len(entries)} headers/social cards.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
