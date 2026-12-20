#!/usr/bin/env python3
"""Validate rtx3090-llm-benchmarks schema, SVG parity, PNG dimensions, and secret/path leaks."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
LEAK_RE = re.compile(
    r"\b10\.161\.|hp_local_llm|/home/hp|/srv/models|hardpro|ghp_|gho_|sk-[A-Za-z0-9]{10}|AKIA|password\s*=|BEGIN (RSA|OPENSSH)"
)


def main() -> int:
    data = json.loads((ROOT / "benchmarks" / "results.json").read_text(encoding="utf-8"))
    assert len(data["models"]) == 4, f"Expected 4 models, got {len(data['models'])}"
    assert len(data["matrix_rows"]) >= 15, "Expected >=15 matrix rows"

    # Check SVGs mirrored into docs/assets
    svgs = sorted((ROOT / "assets").rglob("*.svg"))
    assert len(svgs) == 13, f"Expected 13 SVGs, got {len(svgs)}"
    for s in svgs:
        rel = s.relative_to(ROOT / "assets")
        mirror = ROOT / "docs" / "assets" / rel
        assert mirror.exists(), f"Missing mirror: {mirror}"

    # Check social-preview.png dimensions
    for p in (ROOT / "assets" / "social-preview.png", ROOT / "docs" / "assets" / "social-preview.png"):
        assert p.exists(), f"Missing {p}"
        im = Image.open(p)
        assert im.size == (1200, 640), f"{p} has size {im.size}, expected (1200, 640)"

    # Leak scan across entire repo
    hits = []
    scanned = 0
    for f in ROOT.rglob("*"):
        if not f.is_file() or ".git" in f.parts or "__pycache__" in f.parts:
            continue
        if f.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp", ".pyc"}:
            continue
        scanned += 1
        txt = f.read_text(encoding="utf-8", errors="replace")
        for m in LEAK_RE.finditer(txt):
            # Ignore literal regex pattern inside verify_data.py itself
            if f.name == "verify_data.py":
                continue
            hits.append((str(f.relative_to(ROOT)), m.group(0)))

    print(f"SCHEMA=OK MODELS={len(data['models'])} ROWS={len(data['matrix_rows'])} SVGS={len(svgs)} PNG=1200x640")
    print(f"LEAK_SCAN SCANNED={scanned} HITS={len(hits)}")
    for h in hits[:20]:
        print("  HIT:", h)
    return 1 if hits else 0


if __name__ == "__main__":
    raise SystemExit(main())
