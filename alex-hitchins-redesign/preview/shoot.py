#!/usr/bin/env python3
"""Full-page screenshot of a preview page, sliced top-to-bottom.

Usage:  python3 preview/shoot.py <page> [width]
        python3 preview/shoot.py after-divorce 1440

Dev harness only — not part of the client deliverable.
"""

import pathlib
import shutil
import subprocess
import sys

from PIL import Image

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
SLICE_H = 1100


def shot(url: str, width: int, height: int, dest: pathlib.Path) -> None:
    subprocess.run(
        [CHROME, "--headless", "--disable-gpu", "--hide-scrollbars",
         "--force-device-scale-factor=1", f"--window-size={width},{height}",
         "--virtual-time-budget=8000", f"--screenshot={dest}", url],
        check=True, capture_output=True,
    )


def main() -> None:
    page = sys.argv[1] if len(sys.argv) > 1 else "index"
    width = int(sys.argv[2]) if len(sys.argv) > 2 else 1440
    url = f"http://localhost:4321/preview/{page}.html"

    out = pathlib.Path(f"/tmp/shots/{page}-{width}")
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)

    # First pass at viewport height, then re-shoot tall enough for the whole page.
    probe = out / "_probe.png"
    shot(url, width, 900, probe)

    full = out / "_full.png"
    shot(url, width, 20000, full)

    im = Image.open(full)
    w, h = im.size

    # Trim the empty tail left by over-tall window sizing.
    px = im.convert("RGB").load()
    bottom = h - 1
    ref = px[10, h - 5]
    while bottom > 0 and all(px[x, bottom] == ref for x in range(0, w, 60)):
        bottom -= 1
    bottom = min(h, bottom + 40)

    n = 0
    for y in range(0, bottom, SLICE_H):
        n += 1
        im.crop((0, y, w, min(y + SLICE_H, bottom))).save(out / f"{n:02d}.png")

    probe.unlink()
    full.unlink()
    print(f"{page}: {width}x{bottom} -> {n} slices in {out}")


if __name__ == "__main__":
    main()
