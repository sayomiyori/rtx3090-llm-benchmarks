#!/usr/bin/env python3
"""Render assets/social-preview.svg -> assets/social-preview.png (1200x640)
and QA PNG previews of all main SVG charts via headless Chrome."""
from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
CHROME = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")
QA_DIR = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / ".qa_png"
QA_DIR.mkdir(parents=True, exist_ok=True)

TARGETS = [
    (ROOT / "assets" / "social-preview.svg", ROOT / "assets" / "social-preview.png", 1200, 640),
    (ROOT / "assets" / "hero-banner.svg", QA_DIR / "hero-banner.png", 1200, 360),
    (ROOT / "assets" / "dashboard" / "chart-4model-frontier.svg", QA_DIR / "chart-4model-frontier.png", 1080, 520),
    (ROOT / "assets" / "dashboard" / "chart-4model-throughput.svg", QA_DIR / "chart-4model-throughput.png", 1080, 480),
    (ROOT / "assets" / "dashboard" / "chart-effort-scaling.svg", QA_DIR / "chart-effort-scaling.png", 1080, 460),
    (ROOT / "assets" / "dashboard" / "chart-optimization-deltas.svg", QA_DIR / "chart-optimization-deltas.png", 1080, 470),
    (ROOT / "assets" / "dashboard" / "chart-depth-and-agents.svg", QA_DIR / "chart-depth-and-agents.png", 1080, 490),
]


def render(svg: Path, png: Path, w: int, h: int) -> None:
    png.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tf:
        tf.write(
            f"<!doctype html><html><head><meta charset='utf-8'>"
            f"<style>html,body{{margin:0;padding:0;background:#0A0809;overflow:hidden;}}"
            f"img{{display:block;width:{w}px;height:{h}px;}}</style></head>"
            f"<body><img src='{svg.as_uri()}'></body></html>"
        )
        html_path = Path(tf.name)
    try:
        subprocess.run(
            [
                str(CHROME),
                "--headless=new",
                "--disable-gpu",
                "--hide-scrollbars",
                "--force-device-scale-factor=1",
                f"--window-size={w},{h}",
                f"--screenshot={png}",
                html_path.as_uri(),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    finally:
        html_path.unlink(missing_ok=True)
    im = Image.open(png)
    print(f"OK {png.name}: {im.size}")
    assert im.size == (w, h), f"Expected {(w, h)}, got {im.size} for {png.name}"


def main() -> None:
    if not CHROME.exists():
        raise FileNotFoundError(f"Chrome not found: {CHROME}")
    for svg, png, w, h in TARGETS:
        render(svg, png, w, h)
    dst_docs = ROOT / "docs" / "assets" / "social-preview.png"
    dst_docs.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ROOT / "assets" / "social-preview.png", dst_docs)
    print("Copied social-preview.png to docs/assets/")


if __name__ == "__main__":
    main()
