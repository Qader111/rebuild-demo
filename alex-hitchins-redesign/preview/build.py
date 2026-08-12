#!/usr/bin/env python3
"""Assemble browsable preview pages from the Elementor snippets.

The files in pages/ and partials/ are fragments meant for Elementor HTML
widgets. This stitches them into complete documents under preview/ so the
design can be checked in a real browser before it ever touches WordPress.

Nothing here ships to the client. Run:  python3 preview/build.py
"""

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "preview"

PAGES = [
    ("01-home.html", "index.html", "The Alex Hitchins Experience", "/"),
    ("02-after-divorce.html", "after-divorce.html", "After Divorce", "/after-divorce/"),
    ("03-infidelity-betrayal.html", "infidelity-and-betrayal.html", "Infidelity & Betrayal", "/infidelity-and-betrayal/"),
    ("04-emotional-distance.html", "emotional-distance.html", "Emotional Distance", "/emotional-distance/"),
    ("05-library.html", "library.html", "The Library", "/library/"),
]

# Preview-only stand-ins for the Contact Form 7 shortcodes. The real forms are
# authored inside CF7 using the field tags in components/forms/.
FORMS = {
    "NEWSLETTER": """
<form class="ah-form ah-form--inline" onsubmit="event.preventDefault();alert('Preview only — wired to Contact Form 7 in WordPress.')">
  <div class="ah-form__row">
    <div class="ah-form__field">
      <label class="ah-u-visually-hidden" for="ah-news-email">Email address</label>
      <input id="ah-news-email" type="email" placeholder="Your email address" required>
    </div>
    <button class="ah-btn ah-btn--accent" type="submit">I&rsquo;m Ready To Build</button>
  </div>
  <p class="ah-form__note">No spam. Unsubscribe whenever you want.</p>
</form>""",
    "LEAD-MAGNET-A": """
<form class="ah-form ah-form--inline" onsubmit="event.preventDefault();alert('Preview only — wired to Contact Form 7 in WordPress.')">
  <div class="ah-form__row">
    <div class="ah-form__field">
      <label class="ah-u-visually-hidden" for="ah-lma-email">Email address</label>
      <input id="ah-lma-email" type="email" placeholder="Your email address" required>
    </div>
    <button class="ah-btn ah-btn--primary" type="submit">Send It To Me</button>
  </div>
</form>""",
    "LEAD-MAGNET-B": """
<form class="ah-form ah-form--inline" onsubmit="event.preventDefault();alert('Preview only — wired to Contact Form 7 in WordPress.')">
  <div class="ah-form__row">
    <div class="ah-form__field">
      <label class="ah-u-visually-hidden" for="ah-lmb-email">Email address</label>
      <input id="ah-lmb-email" type="email" placeholder="Your email address" required>
    </div>
    <button class="ah-btn ah-btn--primary" type="submit">Send It To Me</button>
  </div>
</form>""",
    "CONTACT": """
<form class="ah-form" onsubmit="event.preventDefault();alert('Preview only — wired to Contact Form 7 in WordPress.')">
  <div class="ah-form__row">
    <div class="ah-form__field">
      <label class="ah-form__label" for="ah-c-name">Name</label>
      <input id="ah-c-name" type="text" required>
    </div>
    <div class="ah-form__field">
      <label class="ah-form__label" for="ah-c-email">Email</label>
      <input id="ah-c-email" type="email" required>
    </div>
  </div>
  <div class="ah-form__field" style="margin-top:.75rem">
    <label class="ah-form__label" for="ah-c-msg">Message</label>
    <textarea id="ah-c-msg" required></textarea>
  </div>
  <button class="ah-btn ah-btn--primary" type="submit" style="margin-top:1rem">Send Message</button>
</form>""",
}

SHORTCODE = re.compile(
    r'[ \t]*<!--\s*ELEMENTOR: Shortcode widget → \[contact-form-7 id="([A-Z0-9\-]+)"\]\s*-->'
)

SHELL = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} &mdash; preview</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Libre+Baskerville:ital,wght@0,400;0,700;1,400&family=Inter:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="global.css">
<style>
  /* Preview shell only — WordPress supplies these itself. */
  body {{ margin: 0; background: var(--ah-cream-50); }}
</style>
</head>
<body>
{header}
<main>
{body}
</main>
{footer}
</body>
</html>
"""


def render_forms(html: str) -> str:
    return SHORTCODE.sub(lambda m: FORMS.get(m.group(1), f"<!-- unknown form {m.group(1)} -->"), html)


def fix_paths(html: str) -> str:
    """pages/ reference assets/ from the site root; preview/ sits one level in."""
    return html.replace('src="assets/', 'src="../assets/')


def activate_nav(header: str, path: str) -> str:
    needle = f'href="{path}"'
    return header.replace(
        f'<a class="ah-nav__link" {needle}>',
        f'<a class="ah-nav__link ah-nav__link--active" {needle}>',
        1,
    )


def localise_links(html: str) -> str:
    """Rewrite site-absolute page URLs to the flat filenames used in preview/."""
    mapping = {
        'href="/"': 'href="index.html"',
        'href="/after-divorce/"': 'href="after-divorce.html"',
        'href="/infidelity-and-betrayal/"': 'href="infidelity-and-betrayal.html"',
        'href="/emotional-distance/"': 'href="emotional-distance.html"',
        'href="/library/"': 'href="library.html"',
        'href="/library/#': 'href="library.html#',
        'href="/privacy-policy/"': 'href="#"',
        'href="/terms/"': 'href="#"',
    }
    for a, b in mapping.items():
        html = html.replace(a, b)
    return html


def main() -> None:
    OUT.mkdir(exist_ok=True)
    header = (ROOT / "partials/header.html").read_text()
    footer = (ROOT / "partials/footer.html").read_text()

    (OUT / "global.css").write_text((ROOT / "design-system/global.css").read_text())

    built = 0
    for src, dest, title, path in PAGES:
        page = ROOT / "pages" / src
        if not page.exists():
            print(f"  skip {src} (not written yet)")
            continue
        body = fix_paths(render_forms(page.read_text()))
        doc = SHELL.format(
            title=title,
            header=localise_links(activate_nav(header, path)),
            body=localise_links(body),
            footer=localise_links(footer),
        )
        (OUT / dest).write_text(doc)
        print(f"  built {dest}")
        built += 1

    print(f"\n{built} page(s) → {OUT}")


if __name__ == "__main__":
    main()
