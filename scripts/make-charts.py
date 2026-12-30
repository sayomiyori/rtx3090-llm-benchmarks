#!/usr/bin/env python3
"""Deterministic SVG telemetry generator for rtx3090-llm-benchmarks.

Reads `benchmarks/results.json` and generates:
  - assets/hero-banner.svg (1200x360)
  - assets/social-preview.svg (1200x640)
  - assets/dashboard/badge-*.svg (6 KPI cards, 340x140)
  - assets/dashboard/chart-4model-frontier.svg (1080x520)
  - assets/dashboard/chart-4model-throughput.svg (1080x480)
  - assets/dashboard/chart-effort-scaling.svg (1080x460)
  - assets/dashboard/chart-optimization-deltas.svg (1080x460)
  - assets/dashboard/chart-depth-and-agents.svg (1080x500)
And mirrors all SVGs into docs/assets/ so GitHub Pages is self-contained.
"""
from __future__ import annotations

import html
import json
import math
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "benchmarks" / "results.json").read_text(encoding="utf-8"))
ASSETS = ROOT / "assets"
DASH = ASSETS / "dashboard"
DOCS_ASSETS = ROOT / "docs" / "assets"

BG_HERO = "#0A0809"
BG = "#0D0A0B"
SURFACE = "#140F11"
SURFACE_HI = "#1B1417"
TRACK = "#21181B"
STROKE = "#2C1F23"
STROKE_HI = "#462329"

TEXT = "#F4EEEC"
SUB = "#C6B8BB"
MUTED = "#948387"
DIM = "#6F5E62"

ACCENT = "#DC2626"
ACCENT_HI = "#EF4444"

STYLE = """  <style>
    .s { font-family: 'IBM Plex Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; }
    .m { font-family: 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-variant-numeric: tabular-nums; }
  </style>"""


def esc(v: object) -> str:
    return html.escape(str(v))


def svg_head(w: int, h: int, title: str, desc: str, bg: str = BG) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(desc)}">
  <title>{esc(title)}</title>
  <desc>{esc(desc)}</desc>
{STYLE}
  <rect width="{w}" height="{h}" rx="10" fill="{bg}"/>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="9.5" fill="none" stroke="{STROKE}" stroke-width="1"/>"""


def make_hero() -> None:
    h = DATA["dashboard"]["hero"]
    W, H = 1200, 360
    out = [
        svg_head(W, H, h["title"], h["aria"], bg=BG_HERO),
        """  <defs>
    <pattern id="dg" width="18" height="18" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1" fill="#3A1B20" fill-opacity="0.55"/>
    </pattern>
    <linearGradient id="glow" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#DC2626" stop-opacity="0.16"/>
      <stop offset="55%" stop-color="#0A0809" stop-opacity="0"/>
    </linearGradient>
  </defs>""",
        f'  <rect width="{W}" height="{H}" rx="10" fill="url(#glow)"/>',
        f'  <rect x="48" y="0" width="220" height="3" rx="1.5" fill="{ACCENT}"/>',
        '  <rect x="752" y="18" width="430" height="324" rx="8" fill="#0F0B0C" stroke="#24191D" stroke-width="1"/>',
        '  <rect x="760" y="26" width="414" height="308" fill="url(#dg)"/>',
        # Brand breadcrumb
        f"""  <g transform="translate(48, 36)">
    <rect x="0" y="2" width="10" height="10" rx="2" fill="#EF4444"/>
    <rect x="14" y="2" width="10" height="10" rx="2" fill="#38BDF8"/>
    <rect x="28" y="2" width="10" height="10" rx="2" fill="#A78BFA"/>
    <rect x="42" y="2" width="10" height="10" rx="2" fill="#F59E0B"/>
    <rect x="56" y="2" width="10" height="10" rx="2" fill="#10B981"/>
    <text x="78" y="11" class="m" font-size="13" font-weight="500" fill="{SUB}">sayomiyori</text>
    <text x="164" y="11" class="m" font-size="13" fill="{DIM}">/</text>
    <text x="178" y="11" class="m" font-size="12.5" fill="{MUTED}">3× RTX 3090 sm_86 benchmark hub</text>
  </g>""",
        f'  <text x="48" y="112" class="m" font-size="40" font-weight="700" letter-spacing="-1.2" fill="{TEXT}">{esc(h["headline"])}</text>',
        f'  <text x="48" y="148" class="s" font-size="16" fill="{SUB}">{esc(h["subhead"])}</text>',
        f'  <text x="48" y="176" class="m" font-size="11.5" fill="{MUTED}">{esc(h["meta"])}</text>',
    ]
    cw, gap = 164, 10
    for i, cell in enumerate(h["kpis"]):
        cx, cy = 48 + i * (cw + gap), 208
        lead = i == 0
        out.append(f'  <rect x="{cx}" y="{cy}" width="{cw}" height="92" rx="7" fill="{SURFACE}" stroke="{STROKE_HI if lead else STROKE}" stroke-width="1"/>')
        if lead:
            out.append(f'  <rect x="{cx}" y="{cy}" width="{cw}" height="2.5" rx="1" fill="{ACCENT}"/>')
        out.append(f'  <text x="{cx + 14}" y="{cy + 24}" class="m" font-size="10" font-weight="600" fill="{MUTED}">{esc(cell["label"])}</text>')
        out.append(
            f'  <text x="{cx + 14}" y="{cy + 56}" class="m" font-size="24" font-weight="700" fill="{TEXT}">'
            f'{esc(cell["value"])}<tspan font-size="11" font-weight="400" dx="5" fill="{MUTED}">{esc(cell["unit"])}</tspan></text>'
        )
        out.append(f'  <text x="{cx + 14}" y="{cy + 78}" class="m" font-size="9.5" fill="{DIM}">{esc(cell["note"])}</text>')

    out.append(f'  <text x="48" y="330" class="m" font-size="10.8" fill="{DIM}">{esc(h["footer"])}</text>')

    # Right panel: 5 model telemetry cards
    out.append('  <g transform="translate(778, 34)">')
    out.append(f'    <text x="0" y="12" class="m" font-size="10" font-weight="600" fill="{MUTED}">FLAGSHIP 5-MODEL ROSTER</text>')
    out.append(f'    <rect x="294" y="-1" width="84" height="19" rx="4" fill="#1F1114" stroke="{STROKE_HI}"/>')
    out.append(f'    <text x="336" y="12" text-anchor="middle" class="m" font-size="9.2" font-weight="600" fill="{ACCENT_HI}">BAR1 P2P</text>')
    for i, m in enumerate(h["models"]):
        my = 26 + i * 51
        out.append(f'    <rect x="0" y="{my}" width="378" height="44" rx="6" fill="#130E10" stroke="{STROKE}"/>')
        out.append(f'    <rect x="0" y="{my}" width="4" height="44" rx="2" fill="{m["color"]}"/>')
        out.append(f'    <text x="15" y="{my + 19}" class="s" font-size="12.8" font-weight="600" fill="{TEXT}">{esc(m["name"])}</text>')
        out.append(f'    <text x="15" y="{my + 35}" class="m" font-size="9.6" fill="{MUTED}">{esc(m["meta"])}</text>')
        out.append(f'    <text x="364" y="{my + 26}" text-anchor="end" class="m" font-size="11.5" font-weight="600" fill="{m["color"]}">{esc(m["stat"])}</text>')
    out.append(f'    <text x="189" y="298" text-anchor="middle" class="m" font-size="8.3" fill="{DIM}">seppia v0.8.7/#713 · QEngine 2.5 · Basalt · Maya · NInfer</text>')
    out.append("  </g>")
    out.append("</svg>")
    (ASSETS / "hero-banner.svg").write_text("\n".join(out) + "\n", encoding="utf-8")


def make_social_preview() -> None:
    W, H = 1200, 640
    out = [
        svg_head(W, H, "rtx3090-llm-benchmarks social preview", "4 frontier open-weight LLMs benchmarked on 1x-3x RTX 3090", bg=BG_HERO),
        """  <defs>
    <pattern id="sdg" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1.2" fill="#3A1B20" fill-opacity="0.5"/>
    </pattern>
    <linearGradient id="sglow" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#DC2626" stop-opacity="0.22"/>
      <stop offset="45%" stop-color="#0A0809" stop-opacity="0"/>
      <stop offset="100%" stop-color="#F59E0B" stop-opacity="0.10"/>
    </linearGradient>
  </defs>""",
        f'  <rect width="{W}" height="{H}" rx="10" fill="url(#sdg)"/>',
        f'  <rect width="{W}" height="{H}" rx="10" fill="url(#sglow)"/>',
        f'  <rect x="64" y="0" width="280" height="4" rx="2" fill="{ACCENT}"/>',
        # Top pill
        f"""  <g transform="translate(64, 58)">
    <rect x="0" y="0" width="12" height="12" rx="2.5" fill="#EF4444"/>
    <rect x="17" y="0" width="12" height="12" rx="2.5" fill="#38BDF8"/>
    <rect x="34" y="0" width="12" height="12" rx="2.5" fill="#A78BFA"/>
    <rect x="51" y="0" width="12" height="12" rx="2.5" fill="#F59E0B"/>
    <rect x="68" y="0" width="12" height="12" rx="2.5" fill="#10B981"/>
    <text x="94" y="11" class="m" font-size="16" font-weight="600" fill="{SUB}">github.com/sayomiyori</text>
  </g>""",
        f'  <text x="64" y="168" class="m" font-size="60" font-weight="700" letter-spacing="-2" fill="{TEXT}">rtx3090-llm-benchmarks</text>',
        f'  <text x="64" y="218" class="s" font-size="22.5" fill="{SUB}">Qwen4 · Glimmer 1.5 · GLM-5.3-Flash · DeepSeek-V4.1-Flash · Hy4.1-Flash</text>',
        f'  <text x="64" y="254" class="m" font-size="16" fill="{MUTED}">1×, 2× &amp; 3× RTX 3090 (sm_86) · 3×32 GiB BAR1 P2P (52.1 GB/s bi) · EPYC 7543 · 503 GiB RAM</text>',
    ]
    cards = [
        ("915.9", "tok/s", "PEAK SOLO", "Qwen4 TP3 P2P", "#EF4444"),
        ("4,729", "tok/s", "FLEET @48", "QEngine 2.4 stock", "#EF4444"),
        ("98.8%", "162/164", "BEST HUMANEVAL", "DS4.1-1214 2× off", "#F59E0B"),
        ("1M", "tokens", "MAX CONTEXT", "seal2 · 10.4K prefill", "#A78BFA"),
    ]
    cw, gap = 256, 16
    for i, (val, unit, lbl, note, col) in enumerate(cards):
        cx, cy = 64 + i * (cw + gap), 312
        out.append(f'  <rect x="{cx}" y="{cy}" width="{cw}" height="156" rx="10" fill="{SURFACE}" stroke="{STROKE_HI}" stroke-width="1.2"/>')
        out.append(f'  <rect x="{cx}" y="{cy}" width="{cw}" height="4" rx="2" fill="{col}"/>')
        out.append(f'  <text x="{cx + 22}" y="{cy + 40}" class="m" font-size="13" font-weight="600" fill="{MUTED}">{esc(lbl)}</text>')
        out.append(f'  <text x="{cx + 22}" y="{cy + 98}" class="m" font-size="44" font-weight="700" fill="{TEXT}">{esc(val)}</text>')
        out.append(f'  <text x="{cx + 22}" y="{cy + 124}" class="m" font-size="14" font-weight="600" fill="{col}">{esc(unit)}</text>')
        out.append(f'  <text x="{cx + 22}" y="{cy + 144}" class="m" font-size="12" fill="{DIM}">{esc(note)}</text>')

    # Bottom strip of 5 model pills
    pills = [
        ("Qwen4-35B-A3B", "694 / 916 · 1,330 @8", "#EF4444"),
        ("Glimmer 1.5 30B", "404.9 · 375 @8", "#38BDF8"),
        ("GLM-5.3 321B", "69.3 S24 · 95.5 @8", "#A78BFA"),
        ("DS4.1 748B", "98.8% HE · 182 @8", "#F59E0B"),
        ("Hy4.1 220B", "112.5 · 180 @8", "#10B981"),
    ]
    pw, pg = 204, 13
    for i, (name, stat, col) in enumerate(pills):
        px, py = 64 + i * (pw + pg), 506
        out.append(f'  <rect x="{px}" y="{py}" width="{pw}" height="56" rx="8" fill="#130E10" stroke="{STROKE}"/>')
        out.append(f'  <circle cx="{px + 16}" cy="{py + 28}" r="4.5" fill="{col}"/>')
        out.append(f'  <text x="{px + 29}" y="{py + 25}" class="s" font-size="12.5" font-weight="600" fill="{TEXT}">{esc(name)}</text>')
        out.append(f'  <text x="{px + 29}" y="{py + 44}" class="m" font-size="10.8" fill="{MUTED}">{esc(stat)}</text>')

    out.append(f'  <text x="64" y="606" class="m" font-size="12" fill="{DIM}">seppia v0.8.7/#713 · QEngine 2.4/2.5 · Basalt-Ampere · Maya v1.2.40 · NInfer-all · MIT</text>')
    out.append("</svg>")
    (ASSETS / "social-preview.svg").write_text("\n".join(out) + "\n", encoding="utf-8")


def make_badges() -> None:
    DASH.mkdir(parents=True, exist_ok=True)
    for b in DATA["dashboard"]["badges"]:
        W, H = 340, 140
        col = b["accent"]
        out = [
            svg_head(W, H, b["title"], f"{b['value']} {b['unit']} — {b['line1']}"),
            f'  <rect x="18" y="20" width="3.5" height="100" rx="1.75" fill="{col}"/>',
            f'  <text x="36" y="64" class="m" font-size="38" font-weight="700" letter-spacing="-1" fill="{TEXT}">{esc(b["value"])}<tspan font-size="14" font-weight="400" letter-spacing="0" dx="7" fill="{col}">{esc(b["unit"])}</tspan></text>',
            f'  <text x="36" y="90" class="s" font-size="13" font-weight="600" fill="{TEXT}">{esc(b["title"])}</text>',
            f'  <text x="36" y="110" class="m" font-size="10.2" fill="{SUB}">{esc(b["line1"])}</text>',
            f'  <text x="36" y="125" class="m" font-size="9.6" fill="{DIM}">{esc(b["line2"])}</text>',
            "</svg>",
        ]
        (DASH / b["filename"]).write_text("\n".join(out) + "\n", encoding="utf-8")


def chart_frontier() -> None:
    W, H = 1080, 520
    x0, x1, y0, y1 = 96, 1020, 118, 444
    xmin, xmax = 25.0, 1100.0
    ymin, ymax = 92.0, 100.0

    def px(v: float) -> float:
        return x0 + (x1 - x0) * (math.log10(v) - math.log10(xmin)) / (math.log10(xmax) - math.log10(xmin))

    def py(v: float) -> float:
        return y1 - (y1 - y0) * (v - ymin) / (ymax - ymin)

    out = [
        svg_head(W, H, "Pareto Frontier: HumanEval pass@1 vs Honest Decode Speed", "Scatter plot comparing all 4 models on log decode tok/s vs HumanEval pass@1 percentage"),
        f'  <rect x="40" y="0" width="180" height="2.5" fill="{ACCENT}"/>',
        f'  <text x="40" y="42" class="s" font-size="20" font-weight="700" fill="{TEXT}">Pareto Frontier: HumanEval pass@1 vs Honest Decode Speed</text>',
        f'  <text x="40" y="64" class="m" font-size="11.5" fill="{MUTED}">--max-tokens 16384 · log X axis (tok/s, unbuffered / wall) · top-right = faster AND smarter</text>',
    ]

    # Grid
    for yv in range(92, 101, 2):
        y = py(float(yv))
        out.append(f'  <line x1="{x0}" y1="{y:.1f}" x2="{x1}" y2="{y:.1f}" stroke="{TRACK}" stroke-width="1"/>')
        out.append(f'  <text x="{x0 - 12}" y="{y + 4:.1f}" text-anchor="end" class="m" font-size="11" fill="{DIM}">{yv}%</text>')
    for xv in (30, 50, 75, 100, 150, 250, 400, 600, 800):
        x = px(float(xv))
        out.append(f'  <line x1="{x:.1f}" y1="{y0}" x2="{x:.1f}" y2="{y1}" stroke="{TRACK}" stroke-width="1" stroke-dasharray="3 4"/>')
        out.append(f'  <text x="{x:.1f}" y="{y1 + 22}" text-anchor="middle" class="m" font-size="11" fill="{DIM}">{xv}</text>')
    out.append(f'  <text x="{(x0 + x1) / 2:.1f}" y="{y1 + 46}" text-anchor="middle" class="m" font-size="11" fill="{MUTED}">Honest Decode / Wall Speed (tok/s, log scale)</text>')

    # Shaded Pareto quadrant hint
    out.append(f'  <text x="{x1 - 6}" y="{y0 + 18}" text-anchor="end" class="m" font-size="10" fill="{DIM}">BETTER (FASTER + MORE ACCURATE)</text>')

    # Points grouped per model with carefully chosen non-overlapping label offsets
    series = [
        ("Qwen4 (1× seppia)", "#EF4444", [
            (577.1, 93.3, "off · 153", 0, 18, "middle"),
            (492.9, 93.9, "low · 154", -12, 16, "end"),
            (498.6, 95.7, "high · 157", 12, 4, "start"),
            (498.0, 97.6, "xhigh · 160 (97.6%)", 12, -4, "start"),
        ]),
        ("Glimmer 1.5 (1× df2)", "#38BDF8", [
            (144.2, 98.2, "low · 161 (98.2%)", 12, -6, "start"),
            (144.2, 97.6, "med · 160", 12, 4, "start"),
            (144.2, 97.0, "high/xhigh · 159", 12, 14, "start"),
        ]),
        ("GLM-5.3 (3× M / 2× S24)", "#A78BFA", [
            (56.8, 95.7, "M low · 157", -12, 4, "end"),
            (60.8, 96.3, "M high · 158", 12, -6, "start"),
            (50.9, 93.3, "S24 2× · 153", -12, 4, "end"),
        ]),
        ("DS4.1-1214 (2×/3× Maya)", "#F59E0B", [
            (91.5, 95.1, "low · 156", 12, 12, "start"),
            (97.0, 98.8, "off · 162 (98.8% BEST)", 12, -8, "start"),
        ]),
        ("Hy4.1-Flash (3× Basalt/Maya-S)", "#10B981", [
            (65.3, 93.9, "Basalt INT4 · 154", 12, -8, "start"),
            (112.5, 93.3, "Maya-S IQ2 · 153", 12, 14, "start"),
        ]),
    ]

    # Legend row (5 items cleanly spaced across 1000px)
    lx = 40
    for name, col, _ in series:
        out.append(f'  <circle cx="{lx + 5}" cy="90" r="4.5" fill="{col}"/>')
        out.append(f'  <text x="{lx + 14}" y="94" class="m" font-size="9.8" fill="{SUB}">{esc(name)}</text>')
        lx += 200

    # Dashed trajectory lines + dots
    for _, col, pts in series:
        if len(pts) > 1:
            poly = " ".join(f"{px(x):.1f},{py(y):.1f}" for x, y, *_ in pts)
            out.append(f'  <polyline points="{poly}" fill="none" stroke="{col}" stroke-width="1.6" stroke-opacity="0.55" stroke-dasharray="4 3"/>')
        for idx, (xv, yv, lbl, dx, dy, anchor) in enumerate(pts):
            x, y = px(xv), py(yv)
            is_best = "BEST" in lbl or "161" in lbl or "160 (" in lbl
            r = 7.5 if is_best else 5.2
            if is_best:
                out.append(f'  <circle cx="{x:.1f}" cy="{y:.1f}" r="{r + 5}" fill="{col}" fill-opacity="0.16"/>')
            out.append(f'  <circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{col}" stroke="{BG}" stroke-width="1.6"/>')
            out.append(
                f'  <text x="{x + dx:.1f}" y="{y + dy:.1f}" text-anchor="{anchor}" class="m" '
                f'font-size="{10.8 if is_best else 9.8}" font-weight="{700 if is_best else 500}" '
                f'fill="{TEXT if is_best else SUB}">{esc(lbl)}</text>'
            )

    # Extra standalone marker: Qwen4 QEngine 2.4 TP3 P2P (769.6 A-KF, 92.1% HE)
    qx, qy = px(769.6), py(92.1)
    out.append(f'  <rect x="{qx - 5:.1f}" y="{qy - 5:.1f}" width="10" height="10" rx="2" fill="#EF4444" stroke="{BG}" stroke-width="1.5"/>')
    out.append(f'  <text x="{qx:.1f}" y="{qy - 12:.1f}" text-anchor="middle" class="m" font-size="9.5" fill="{SUB}">TP3 A-KF · 151</text>')
    # Also mark B TP3 solo speed (915.9)
    qbx, qby = px(915.9), py(92.0)
    out.append(f'  <line x1="{qbx:.1f}" y1="{y0}" x2="{qbx:.1f}" y2="{y1}" stroke="#EF4444" stroke-opacity="0.28" stroke-dasharray="2 3"/>')
    out.append(f'  <text x="{qbx - 5:.1f}" y="{y0 + 36}" text-anchor="end" class="m" font-size="9.2" fill="#EF4444">915.9 TP3 B</text>')

    out.append("</svg>")
    (DASH / "chart-4model-frontier.svg").write_text("\n".join(out) + "\n", encoding="utf-8")


def chart_throughput() -> None:
    W, H = 1080, 560
    x0, x1 = 312, 1006
    vmax = 620.0
    px = lambda v: x0 + (x1 - x0) * (v / vmax)

    rows = [
        ("Qwen4-35B-A3B", "1× seppia + DFlash2 (128K)", "#EF4444", [
            ("short_code", 575.8), ("batch @8", 487.8), ("batch @1", 469.2), ("club code T=0", 474.1)
        ]),
        ("Glimmer 1.5 30B", "1× glimmer-turbo + BF16 tree/df2", "#38BDF8", [
            ("short_code", 404.9), ("batch @8", 375.4), ("batch @1", 207.0), ("club code T=0", 154.1)
        ]),
        ("DeepSeek-V4.1-1214", "3× Maya TP3 P2P (DSpark off @8*)", "#F59E0B", [
            ("short_code", 157.9), ("batch @8", 182.2), ("batch @1", 102.0), ("club code T=0", 132.8)
        ]),
        ("Hy4.1-Flash", "3× Maya-S solo / Basalt INT4 @8*", "#10B981", [
            ("short_code", 112.5), ("batch @8", 173.8), ("batch @1", 108.2), ("club code T=0", 110.5)
        ]),
        ("GLM-5.3-Flash", "3× Maya-M MTP p32k cal", "#A78BFA", [
            ("short_code", 64.6), ("batch @8", 95.5), ("batch @1", 56.8), ("club code T=0", 75.5)
        ]),
    ]

    bar_colors = ["#EF4444", "#F59E0B", "#38BDF8", "#A78BFA"]
    bar_labels = ["short_code (honest)", "batch @8 (agg)", "batch @1 (solo)", "club code (T=0)"]

    out = [
        svg_head(W, H, "5-Model Honest Throughput Comparison", "Grouped horizontal bar chart of short_code, batch @8, batch @1, and club code across all 5 models"),
        f'  <rect x="40" y="0" width="180" height="2.5" fill="{ACCENT}"/>',
        f'  <text x="40" y="42" class="s" font-size="20" font-weight="700" fill="{TEXT}">Throughput Comparison Across 5 Models (tok/s, honest wall)</text>',
        f'  <text x="40" y="64" class="m" font-size="11.2" fill="{MUTED}">128K context · DS4 TP3 DSpark OFF @8 = 182.2 (154.5 w/ DSpark) · Hy4.1 @8 = Basalt INT4 173.8 (180.3 sweep)</text>',
    ]
    lx = x0
    for lbl, col in zip(bar_labels, bar_colors):
        out.append(f'  <rect x="{lx}" y="82" width="11" height="11" rx="2" fill="{col}"/>')
        out.append(f'  <text x="{lx + 16}" y="92" class="m" font-size="10.2" fill="{SUB}">{esc(lbl)}</text>')
        lx += 174

    y_top, y_bot = 112, 514
    for tick in range(0, 601, 100):
        x = px(float(tick))
        out.append(f'  <line x1="{x:.1f}" y1="{y_top}" x2="{x:.1f}" y2="{y_bot}" stroke="{TRACK}" stroke-width="1"/>')
        out.append(f'  <text x="{x:.1f}" y="{y_bot + 20}" text-anchor="middle" class="m" font-size="10.5" fill="{DIM}">{tick}</text>')

    group_h = 80
    for gi, (name, sub, mcol, items) in enumerate(rows):
        gy = y_top + gi * group_h + 6
        out.append(f'  <rect x="28" y="{gy - 2}" width="{W - 56}" height="70" rx="6" fill="{SURFACE}" stroke="{STROKE}"/>')
        out.append(f'  <rect x="28" y="{gy - 2}" width="4" height="70" rx="2" fill="{mcol}"/>')
        out.append(f'  <text x="{x0 - 16}" y="{gy + 28}" text-anchor="end" class="s" font-size="13.5" font-weight="600" fill="{TEXT}">{esc(name)}</text>')
        out.append(f'  <text x="{x0 - 16}" y="{gy + 46}" text-anchor="end" class="m" font-size="9.8" fill="{MUTED}">{esc(sub)}</text>')
        for bi, ((_, val), bcol) in enumerate(zip(items, bar_colors)):
            by = gy + 4 + bi * 15
            bw = max(2.0, px(val) - x0)
            out.append(f'  <rect x="{x0}" y="{by}" width="{bw:.1f}" height="11.5" rx="2.5" fill="{bcol}"/>')
            out.append(f'  <text x="{x0 + bw + 7:.1f}" y="{by + 9.5}" class="m" font-size="10" fill="{SUB}">{val:.1f}</text>')

    out.append(f'  <text x="40" y="{y_bot + 38}" class="m" font-size="9.6" fill="{DIM}">Note: Qwen4 QEngine 2.4 --replicas 3 hits 4,729 tok/s @48 stock (omitted for scale). qwen4_fast v0.4.1 hits 666.5 HE wall &amp; 510.7 club code.</text>')
    out.append("</svg>")
    (DASH / "chart-4model-throughput.svg").write_text("\n".join(out) + "\n", encoding="utf-8")


def chart_effort_scaling() -> None:
    W, H = 1080, 460
    # Left panel: HumanEval pass@1 vs Effort
    lx0, lx1, y0, y1 = 84, 512, 128, 392
    # Right panel: Total tokens burned (K)
    rx0, rx1 = 602, 1028
    cats = ["off", "low", "med", "high", "xhigh"]
    cpx = lambda base0, base1, i: base0 + (base1 - base0) * (i / (len(cats) - 1))
    py_he = lambda v: y1 - (y1 - y0) * (v - 92.0) / 8.0
    py_tok = lambda v: y1 - (y1 - y0) * (v / 400.0)

    out = [
        svg_head(W, H, "Reasoning Effort Scaling: Accuracy vs Token Burn", "Dual panel showing HumanEval pass@1 and total tokens burned across off, low, med, high, and xhigh"),
        f'  <rect x="40" y="0" width="180" height="2.5" fill="{ACCENT}"/>',
        f'  <text x="40" y="42" class="s" font-size="20" font-weight="700" fill="{TEXT}">Reasoning Effort Scaling: Opposite Behaviors Across 4 Models</text>',
        f'  <text x="40" y="64" class="m" font-size="11.5" fill="{MUTED}">Fair --max-tokens 16384 budget · DS4 off wins (98.8% in 27K tok) · Glimmer saturates at low · Qwen4 climbs to xhigh</text>',
        # Legend
        f'  <circle cx="48" cy="88" r="4.5" fill="#EF4444"/><text x="58" y="92" class="m" font-size="10.5" fill="{SUB}">Qwen4-35B-A3B</text>',
        f'  <circle cx="204" cy="88" r="4.5" fill="#38BDF8"/><text x="214" y="92" class="m" font-size="10.5" fill="{SUB}">Glimmer 1.5 30B</text>',
        f'  <circle cx="364" cy="88" r="4.5" fill="#A78BFA"/><text x="374" y="92" class="m" font-size="10.5" fill="{SUB}">GLM-5.3-Flash (M)</text>',
        f'  <circle cx="534" cy="88" r="4.5" fill="#F59E0B"/><text x="544" y="92" class="m" font-size="10.5" fill="{SUB}">DS4.1-1214 (tp2u, high=140*)</text>',
        # Panel titles
        f'  <text x="{lx0}" y="114" class="m" font-size="11.5" font-weight="600" fill="{TEXT}">HumanEval pass@1 (%)</text>',
        f'  <text x="{rx0}" y="114" class="m" font-size="11.5" font-weight="600" fill="{TEXT}">Total Tokens Burned (K tokens)</text>',
    ]

    for yv in range(92, 101, 2):
        y = py_he(float(yv))
        out.append(f'  <line x1="{lx0}" y1="{y:.1f}" x2="{lx1}" y2="{y:.1f}" stroke="{TRACK}"/>')
        out.append(f'  <text x="{lx0 - 10}" y="{y + 4:.1f}" text-anchor="end" class="m" font-size="10" fill="{DIM}">{yv}%</text>')
    for yv in range(0, 401, 100):
        y = py_tok(float(yv))
        out.append(f'  <line x1="{rx0}" y1="{y:.1f}" x2="{rx1}" y2="{y:.1f}" stroke="{TRACK}"/>')
        out.append(f'  <text x="{rx0 - 10}" y="{y + 4:.1f}" text-anchor="end" class="m" font-size="10" fill="{DIM}">{yv}K</text>')

    for i, c in enumerate(cats):
        out.append(f'  <text x="{cpx(lx0, lx1, i):.1f}" y="{y1 + 22}" text-anchor="middle" class="m" font-size="10.5" fill="{SUB}">{c}</text>')
        out.append(f'  <text x="{cpx(rx0, rx1, i):.1f}" y="{y1 + 22}" text-anchor="middle" class="m" font-size="10.5" fill="{SUB}">{c}</text>')

    he_series = [
        ("#EF4444", [(0, 93.3), (1, 93.9), (3, 95.7), (4, 97.6)]),
        ("#38BDF8", [(1, 98.2), (2, 97.6), (3, 97.0), (4, 97.0)]),
        ("#A78BFA", [(1, 95.7), (3, 96.3)]),
        ("#F59E0B", [(0, 98.8), (1, 95.1), (3, 97.9)]),
    ]
    tok_series = [
        ("#EF4444", [(0, 33.0), (1, 80.4), (3, 151.4), (4, 110.4)]),
        ("#38BDF8", [(1, 44.0), (2, 145.7), (3, 312.4), (4, 365.6)]),
        ("#A78BFA", [(1, 29.1), (3, 82.5)]),
        ("#F59E0B", [(0, 27.1), (1, 220.1)]),
    ]

    for col, pts in he_series:
        poly = " ".join(f"{cpx(lx0, lx1, i):.1f},{py_he(v):.1f}" for i, v in pts)
        out.append(f'  <polyline points="{poly}" fill="none" stroke="{col}" stroke-width="2.4" stroke-linejoin="round"/>')
        for i, v in pts:
            x, y = cpx(lx0, lx1, i), py_he(v)
            hollow = (col == "#F59E0B" and i == 3)
            out.append(f'  <circle cx="{x:.1f}" cy="{y:.1f}" r="4.8" fill="{BG if hollow else col}" stroke="{col}" stroke-width="2"/>')

    for col, pts in tok_series:
        poly = " ".join(f"{cpx(rx0, rx1, i):.1f},{py_tok(v):.1f}" for i, v in pts)
        out.append(f'  <polyline points="{poly}" fill="none" stroke="{col}" stroke-width="2.4" stroke-linejoin="round"/>')
        for i, v in pts:
            x, y = cpx(rx0, rx1, i), py_tok(v)
            out.append(f'  <circle cx="{x:.1f}" cy="{y:.1f}" r="4.8" fill="{col}" stroke="{BG}" stroke-width="1.5"/>')

    # High-signal callouts
    out.append(f'  <text x="{cpx(lx0, lx1, 0) + 8:.1f}" y="{py_he(98.8) - 8:.1f}" class="m" font-size="9.5" font-weight="600" fill="#F59E0B">98.8%</text>')
    out.append(f'  <text x="{cpx(lx0, lx1, 4):.1f}" y="{py_he(97.6) - 10:.1f}" text-anchor="end" class="m" font-size="9.5" font-weight="600" fill="#EF4444">97.6%</text>')
    out.append(f'  <text x="{cpx(rx0, rx1, 4) - 6:.1f}" y="{py_tok(365.6) - 10:.1f}" text-anchor="end" class="m" font-size="9.5" font-weight="600" fill="#38BDF8">365.6K (8.3× low)</text>')
    out.append(f'  <text x="{cpx(rx0, rx1, 1) + 8:.1f}" y="{py_tok(220.1) - 4:.1f}" class="m" font-size="9.5" font-weight="600" fill="#F59E0B">220.1K</text>')
    out.append(f'  <text x="{cpx(rx0, rx1, 0) + 6:.1f}" y="{py_tok(27.1) + 18:.1f}" class="m" font-size="9.5" font-weight="600" fill="#F59E0B">27.1K</text>')
    out.append(f'  <text x="40" y="438" class="m" font-size="9.6" fill="{DIM}">*DS4.1-1214 high is partial (137/140 completed in 45 min budget; hollow ring). Glimmer cannot disable thinking (enable_thinking=false ignored).</text>')
    out.append("</svg>")
    (DASH / "chart-effort-scaling.svg").write_text("\n".join(out) + "\n", encoding="utf-8")


def chart_optimizations() -> None:
    W, H = 1080, 470
    x0, x1 = 352, 916
    opts = [
        ("Glimmer 1.5 · glimmer-turbo + BF16", "1×3090 UD-IQ4_XS (short_code)", 55.5, 404.9, "55.5 → 404.9 tok/s", "7.3×", "#38BDF8", 960.0),
        ("Qwen4 · BAR1 P2P + QEngine 2.4 TP3", "1× QE 2.2 → TP3 P2P (short_code)", 508.6, 915.9, "508.6 → 915.9 tok/s", "+80%", "#EF4444", 960.0),
        ("GLM-5.3 · Maya-S24 vs Maya-M (2×)", "2×3090 MTP --prefill 32768", 49.2, 69.3, "49.2 → 69.3 tok/s", "+41%", "#A78BFA", 125.0),
        ("GLM-5.3 · PCIe share 0.75 → 0.25", "3×3090 calibration sweep", 40.6, 62.2, "40.6 → 62.2 tok/s", "+53%", "#A78BFA", 125.0),
        ("DS4.1 · MAYA_DS4_TP_GGUF_UNEVEN=1", "2×3090 tp1 → tp2 (batch @8 agg)", 90.5, 109.0, "90.5 → 109.0 tok/s", "+20%", "#F59E0B", 125.0),
        ("DS4.1 · --dspark none @8 streams", "2×3090 tp1 (batch @8 agg)", 90.5, 117.8, "90.5 → 117.8 tok/s", "+30%", "#F59E0B", 125.0),
        ("DS4.1 · thinking=off on HumanEval", "2,388s (95.1%) → 424s (98.8%)", 423.8, 2387.6, "2,388s → 424s", "5.6× faster", "#F59E0B", 2500.0),
    ]

    out = [
        svg_head(W, H, "Highest-Impact RTX 3090 Optimizations", "Before and after dumbbell chart showing measured gains across all 4 models"),
        f'  <rect x="40" y="0" width="180" height="2.5" fill="{ACCENT}"/>',
        f'  <text x="40" y="42" class="s" font-size="20" font-weight="700" fill="{TEXT}">What Actually Moved the Needle: Before → After</text>',
        f'  <text x="40" y="64" class="m" font-size="11.5" fill="{MUTED}">Each bar normalized to its own scale · hollow dot = baseline · solid dot = tuned · exact measured delta on right</text>',
    ]
    y_start, row_h = 98, 49
    for i, (title, sub, bef, aft, txt_vals, delta, col, scale) in enumerate(opts):
        y = y_start + i * row_h
        is_inv = i == 6
        v_lo, v_hi = (aft, bef) if is_inv else (bef, aft)
        px_b = x0 + (x1 - x0) * (v_lo / scale)
        px_a = x0 + (x1 - x0) * (v_hi / scale)
        out.append(f'  <rect x="28" y="{y - 16}" width="{W - 56}" height="42" rx="6" fill="{SURFACE}" stroke="{STROKE}"/>')
        out.append(f'  <rect x="28" y="{y - 16}" width="3.5" height="42" rx="1.75" fill="{col}"/>')
        out.append(f'  <text x="{x0 - 16}" y="{y + 2}" text-anchor="end" class="s" font-size="12.5" font-weight="600" fill="{TEXT}">{esc(title)}</text>')
        out.append(f'  <text x="{x0 - 16}" y="{y + 17}" text-anchor="end" class="m" font-size="9.3" fill="{DIM}">{esc(sub)}</text>')
        out.append(f'  <line x1="{x0}" y1="{y + 5}" x2="{x1}" y2="{y + 5}" stroke="{TRACK}" stroke-width="6" stroke-linecap="round"/>')
        lo, hi = min(px_b, px_a), max(px_b, px_a)
        out.append(f'  <line x1="{lo:.1f}" y1="{y + 5}" x2="{hi:.1f}" y2="{y + 5}" stroke="{col}" stroke-width="6" stroke-linecap="round"/>')
        out.append(f'  <circle cx="{px_b:.1f}" cy="{y + 5}" r="5" fill="{BG}" stroke="{SUB}" stroke-width="2"/>')
        out.append(f'  <circle cx="{px_a:.1f}" cy="{y + 5}" r="6" fill="{col}" stroke="{TEXT}" stroke-width="1.2"/>')
        out.append(f'  <text x="{x1 + 14}" y="{y + 1}" class="m" font-size="11.5" font-weight="700" fill="{col}">{esc(delta)}</text>')
        out.append(f'  <text x="{x1 + 14}" y="{y + 16}" class="m" font-size="9" fill="{MUTED}">{esc(txt_vals)}</text>')

    out.append(f'  <text x="40" y="{H - 14}" class="m" font-size="9.6" fill="{DIM}">All baseline and tuned figures measured on the same hardware; raw logs live under results/ and sibling repos.</text>')
    out.append("</svg>")
    (DASH / "chart-optimization-deltas.svg").write_text("\n".join(out) + "\n", encoding="utf-8")


def chart_depth_agents() -> None:
    W, H = 1080, 560
    out = [
        svg_head(W, H, "Long Context Prefill/Decode and 9-Task Agent Loop", "Dual panel showing 82K-104K realdepth prefill/decode and 9-task tool-calling agent mean latency across 5 models"),
        f'  <rect x="40" y="0" width="180" height="2.5" fill="{ACCENT}"/>',
        f'  <text x="40" y="42" class="s" font-size="20" font-weight="700" fill="{TEXT}">Long Context (~82K–104K) &amp; 9-Task Tool-Calling Agent Loop</text>',
        f'  <text x="40" y="64" class="m" font-size="11.2" fill="{MUTED}">All 5 models pass 9/9 agent tasks on their recommended engine (active params: 3B, 30B, 12B, 18B+offload, 748B)</text>',
        # Left panel: realdepth prefill
        f'  <text x="40" y="106" class="m" font-size="12" font-weight="600" fill="{TEXT}">Cold Prefill @ ~82K–104K Real Text (tok/s)</text>',
        # Right panel: agent serial
        f'  <text x="540" y="106" class="m" font-size="12" font-weight="600" fill="{TEXT}">9-Task Agent Loop · Serial Mean Latency (s/task)</text>',
    ]

    prefill = [
        ("Qwen4 (seppia v0.8.2)", 10407, "288.1 dec · +35% cold", "#EF4444"),
        ("Qwen4 (QE 2.5 A-KF)", 9315, "270.6 dec @104K cold", "#F87171"),
        ("DS4.1 (3× Maya TP3)", 3452, "81.6 dec @102K (p1)", "#F59E0B"),
        ("GLM-5.3 (3× M MTP)", 2378, "64.5 dec @97.8K", "#A78BFA"),
        ("GLM-5.3 (2× S24 MTP)", 2088, "60.1 dec @97.8K", "#8B5CF6"),
        ("Hy4.1 (3× Basalt INT4)", 1924, "61.0 dec (Maya-S: 96.3)", "#10B981"),
        ("Glimmer (1× la v0.9.1.2)", 1343, "49.9 dec (turbo: 92.1 dec)", "#38BDF8"),
    ]
    lx0, lx1 = 192, 470
    for i, (lbl, val, note, col) in enumerate(prefill):
        y = 126 + i * 53
        bw = (lx1 - lx0) * (val / 11500.0)
        out.append(f'  <text x="{lx0 - 10}" y="{y + 14}" text-anchor="end" class="s" font-size="11.5" font-weight="500" fill="{TEXT}">{esc(lbl)}</text>')
        out.append(f'  <text x="{lx0 - 10}" y="{y + 29}" text-anchor="end" class="m" font-size="9.2" fill="{DIM}">{esc(note)}</text>')
        out.append(f'  <rect x="{lx0}" y="{y + 6}" width="{lx1 - lx0}" height="18" rx="3" fill="{TRACK}"/>')
        out.append(f'  <rect x="{lx0}" y="{y + 6}" width="{bw:.1f}" height="18" rx="3" fill="{col}"/>')
        out.append(f'  <text x="{lx0 + bw + 7:.1f}" y="{y + 19}" class="m" font-size="10.5" font-weight="600" fill="{TEXT}">{val:,}</text>')

    agents = [
        ("Qwen4 (1× seppia)", 3.4, "9/9 · p4 331.2 · panel 5/7", "#EF4444"),
        ("Glimmer 1.5 (1× turbo)", 6.8, "9/9 · 92.1 dec @91K · 7/7", "#38BDF8"),
        ("GLM-5.3 (3× M DF2)", 15.5, "9/9 · p4 38.2 · panel 3/7", "#A78BFA"),
        ("DS4.1 (3× Maya TP3)", 23.4, "9/9 · p4 79.0 · panel 7/7", "#F59E0B"),
        ("Hy4.1 (3× Basalt INT4)", 47.9, "9/9 · p4 89.8 · panel 6/7", "#10B981"),
    ]
    rx0, rx1 = 748, 998
    for i, (lbl, val, note, col) in enumerate(agents):
        y = 132 + i * 73
        bw = (rx1 - rx0) * (val / 55.0)
        out.append(f'  <rect x="540" y="{y - 8}" width="512" height="58" rx="6" fill="{SURFACE}" stroke="{STROKE}"/>')
        out.append(f'  <text x="{rx0 - 14}" y="{y + 15}" text-anchor="end" class="s" font-size="11.5" font-weight="600" fill="{TEXT}">{esc(lbl)}</text>')
        out.append(f'  <text x="{rx0 - 14}" y="{y + 33}" text-anchor="end" class="m" font-size="9.2" fill="{DIM}">{esc(note)}</text>')
        out.append(f'  <rect x="{rx0}" y="{y + 11}" width="{rx1 - rx0}" height="16" rx="3" fill="{TRACK}"/>')
        out.append(f'  <rect x="{rx0}" y="{y + 11}" width="{bw:.1f}" height="16" rx="3" fill="{col}"/>')
        out.append(f'  <text x="{rx0 + bw + 7:.1f}" y="{y + 23}" class="m" font-size="11" font-weight="700" fill="{col}">{val:.1f}s</text>')

    out.append(f'  <text x="40" y="518" class="m" font-size="9.5" fill="{MUTED}">Lower latency is faster. DS4 3× TP3 cut serial mean from 47.7s (2×) to 23.4s; Hy4.1 Basalt INT4 passed 9/9 vs Maya-S IQ2 6/9.</text>')
    out.append(f'  <text x="40" y="538" class="m" font-size="9.5" fill="{DIM}">Qwen4 is the only model verified at 1M context (seal2 KV, 974K–1,021K, 2/2 needles, 136–166 tok/s in 20–23 GiB VRAM).</text>')
    out.append("</svg>")
    (DASH / "chart-depth-and-agents.svg").write_text("\n".join(out) + "\n", encoding="utf-8")


def mirror_to_docs() -> None:
    if DOCS_ASSETS.exists():
        shutil.rmtree(DOCS_ASSETS)
    shutil.copytree(ASSETS, DOCS_ASSETS)


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    DASH.mkdir(parents=True, exist_ok=True)
    make_hero()
    make_social_preview()
    make_badges()
    chart_frontier()
    chart_throughput()
    chart_effort_scaling()
    chart_optimizations()
    chart_depth_agents()
    mirror_to_docs()
    svgs = list(ASSETS.rglob("*.svg"))
    print(f"Generated {len(svgs)} SVGs and mirrored to docs/assets/")


if __name__ == "__main__":
    main()
