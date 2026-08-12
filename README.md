# thealexhitchins.com — concept redesign

An unofficial, speculative redesign of [thealexhitchins.com](https://thealexhitchins.com),
built to pitch. Not affiliated with or commissioned by Alex Hitchins. All book covers,
photography, and copy belong to him.

**Live demo:** https://qader111.github.io/rebuild-demo/

The demo is served with `noindex, nofollow` and a blanket `robots.txt` so it can't be
indexed or mistaken for the real site.

---

## What this is

The current site runs on Beacons, a link-in-bio builder. The offers are strong; the
presentation isn't. This is a five-page rebuild delivered as plain HTML and CSS for
**Elementor (free)** on WordPress — no PHP theme, no build step, no page-builder lock-in.

| | |
|---|---|
| [`alex-hitchins-redesign/`](alex-hitchins-redesign) | The deliverable. Start with its [README](alex-hitchins-redesign/README.md). |
| [`docs/`](docs) | The built demo site that GitHub Pages serves. Generated — don't hand-edit. |

## Rebuilding the demo

```bash
cd alex-hitchins-redesign && python3 preview/build_pages.py
```

Writes `docs/` from `pages/` and `partials/`. Commit the result to update the live demo.

## Notes for the pitch

- **Two of Alex's books are currently unbuyable from his own Library page.** Both
  *You Lost Everything. Now What?* and *She Cheated. Now What?* are listed twice in his
  Beacons store, and the Library links to the copies that return HTTP 500. Details in
  [`data/product-catalog.md`](alex-hitchins-redesign/data/product-catalog.md).
- The homepage never links to his three topic landing pages. This build routes to them.
- The Library holds 34 products with no way to navigate them. This build adds a
  category nav, and includes four products the current Library omits entirely.

## Before anything ships

The testimonials on the homepage are clearly marked placeholders, and the photography
came from the current site and needs its licensing confirmed. See the
[deliverable README](alex-hitchins-redesign/README.md#before-this-goes-live).
