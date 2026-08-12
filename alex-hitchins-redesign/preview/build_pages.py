#!/usr/bin/env python3
"""Build the standalone demo site published to GitHub Pages.

Reuses the preview builder, then makes the output self-contained:
copies assets in, and adds the crawler blocks that keep a spec pitch site
out of search results.

    python3 preview/build_pages.py     ->  ../docs/

`docs/` on the default branch is what GitHub Pages serves. Nothing in it is
hand-edited — re-run this after changing anything in pages/ or partials/.
"""

import pathlib
import re
import shutil
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build as preview  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT.parent / "docs"

# A spec redesign carrying a real person's name, portrait, and book covers
# should not be indexable — it must never turn up in search next to, or
# instead of, Alex's own site.
NOINDEX = '<meta name="robots" content="noindex, nofollow">'

ROBOTS = """User-agent: *
Disallow: /
"""


def main() -> None:
    if DOCS.exists():
        shutil.rmtree(DOCS)
    DOCS.mkdir(parents=True)

    header = (ROOT / "partials/header.html").read_text()
    footer = (ROOT / "partials/footer.html").read_text()

    (DOCS / "global.css").write_text((ROOT / "design-system/global.css").read_text())

    built = []
    for src, dest, title, path in preview.PAGES:
        page = ROOT / "pages" / src
        if not page.exists():
            continue
        # No ../ hop here: docs/ holds its own copy of assets/.
        body = preview.render_forms(page.read_text())
        doc = preview.SHELL.format(
            title=title,
            header=preview.localise_links(preview.activate_nav(header, path)),
            body=preview.localise_links(body),
            footer=preview.localise_links(footer),
        )
        doc = doc.replace("<title>", NOINDEX + "\n<title>", 1)

        # The preview shell tags every title "— preview"; this one is shown
        # to a client, so give it the real thing.
        brand = "The Alex Hitchins Experience"
        safe = title.replace("&", "&amp;")
        real = brand if title == brand else f"{safe} &mdash; {brand}"
        doc = re.sub(r"<title>.*?</title>", f"<title>{real}</title>", doc, count=1, flags=re.S)

        (DOCS / dest).write_text(doc)
        built.append(dest)

    shutil.copytree(ROOT / "assets", DOCS / "assets")
    (DOCS / "robots.txt").write_text(ROBOTS)
    (DOCS / ".nojekyll").touch()  # serve files verbatim, no Jekyll pass

    size = sum(f.stat().st_size for f in DOCS.rglob("*") if f.is_file())
    print(f"{len(built)} pages -> {DOCS}  ({size/1_048_576:.1f} MB)")
    for b in built:
        print(f"  {b}")


if __name__ == "__main__":
    main()
