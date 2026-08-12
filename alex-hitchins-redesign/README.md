# The Alex Hitchins Experience — WordPress build

A five-page redesign of [thealexhitchins.com](https://thealexhitchins.com), built as
plain HTML and CSS to be pasted into **Elementor (free)** on a blank WordPress install.

No PHP theme, no build step, no framework. Every page is a stack of HTML snippets and
one shared stylesheet.

---

## What's in here

```
design-system/global.css   The entire stylesheet. Pasted once, styles all five pages.
partials/                  Header and footer. Authored once, applied site-wide.
pages/                     One file per page; each is an ordered stack of sections.
components/forms/          Contact Form 7 setup for the four forms.
data/                      Product catalogue — titles, prices, and store links.
assets/images/             Book covers and photography, already web-optimised.
preview/                   Dev harness for viewing the pages in a browser. Not deployed.
```

---

## Setup, in order

### 1. Plugins

| Plugin | Why | Cost |
|---|---|---|
| **Elementor** | The page builder. Free tier is enough — nothing here needs Pro. | Free |
| **Ultimate Addons for Elementor** | Adds a header/footer builder, which free Elementor lacks. (This is what the old "Header Footer Elementor" plugin became.) | Free |
| **Contact Form 7** | The four forms. Emails submissions straight to the owner. | Free |
| **WP Mail SMTP** | Only if test emails land in spam. Usually needed on shared hosting. | Free |

Any lightweight theme works — Hello Elementor or Astra are both fine. The styling here
is self-contained, so the theme is doing almost nothing.

### 2. Fonts

**Elementor → Site Settings → Global Fonts**, or add to the theme's `<head>`:

```html
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Libre+Baskerville:ital,wght@0,400;0,700;1,400&family=Inter:wght@400;500;600;700&display=swap">
```

Libre Baskerville for headlines (carried over from the current site), Inter for
everything else.

### 3. The stylesheet

Copy all of `design-system/global.css` into **Appearance → Customize → Additional CSS**
and publish.

That field is a WordPress core feature, not an Elementor one — which is how this gets a
single shared stylesheet without needing Elementor Pro. Paste it once and it applies
everywhere. Every class is prefixed `ah-`, so nothing collides with the theme or with
Elementor's own `elementor-*` classes.

### 4. Images

Upload everything under `assets/images/` to the **Media Library**, then update the
`src` paths in the page files to the URLs WordPress assigns. A find-and-replace of
`assets/images/` for `/wp-content/uploads/2026/08/` usually does the whole job in one
pass — check one image renders before doing the rest.

Covers are 400×600 WebP, photography is WebP under 140KB. All of it is already sized
for the web; don't re-upload the originals.

### 5. Header and footer

**Ultimate Addons → Header Footer Builder → Add New.**

- Type **Header**, Display On **Entire Website** → one HTML widget → paste `partials/header.html`
- Type **Footer**, Display On **Entire Website** → one HTML widget → paste `partials/footer.html`

The header includes its own mobile menu script. The active nav link is set
automatically by matching the current URL, so there's nothing to configure per page.

### 6. Pages

Create five pages with these exact slugs — the nav and cross-links depend on them:

| Page | Slug | File |
|---|---|---|
| Home | `/` (set as front page) | `pages/01-home.html` |
| After Divorce | `after-divorce` | `pages/02-after-divorce.html` |
| Infidelity & Betrayal | `infidelity-and-betrayal` | `pages/03-infidelity-betrayal.html` |
| Emotional Distance | `emotional-distance` | `pages/04-emotional-distance.html` |
| Library | `library` | `pages/05-library.html` |

Set each page's template to **Elementor Full Width** or **Elementor Canvas** so the
theme doesn't add its own container padding.

Each `<!-- ===== N. NAME ===== -->` block in a page file is one Elementor Section
containing one HTML widget. Add them in order. Set the Section's own padding to zero —
the CSS handles all spacing itself.

### 7. Forms

See `components/forms/README.md`. Four forms in Contact Form 7, each placed with an
Elementor **Shortcode** widget wherever a page file has an
`<!-- ELEMENTOR: Shortcode widget → … -->` comment.

---

## Before this goes live

- [ ] **Testimonials.** The three cards on the homepage are marked placeholders. Replace
      them with real, permissioned quotes — or delete the section. Do not publish
      invented reviews.
- [ ] **Video.** Swap the placeholder in the homepage "Watch" section for the real
      YouTube embed.
- [ ] **Contact address.** `hello@thealexhitchins.com` on the Library page is a guess.
- [ ] **Privacy Policy and Terms** pages, linked from the footer.
- [ ] **Photography rights.** The four photographs came from the current site and appear
      to be stock or AI-generated. Confirm Alex holds a licence, or replace them.
- [ ] **Test every form** and check the spam folder.
- [ ] **Two dead product listings on Alex's store.** His current Library page links
      *You Lost Everything. Now What?* and *She Cheated. Now What?* to Beacons listings
      that return HTTP 500 — those two books cannot be bought from the page built for
      buying. This build points at the working listings, but Alex should delete the dead
      duplicates on his end. Details in `data/product-catalog.md`.

---

## Previewing before WordPress

```bash
python3 preview/build.py && python3 -m http.server 4321 --directory .
```

Then open `http://localhost:4321/preview/`. The build script stitches the partials and
page snippets into complete documents and swaps the CF7 shortcodes for working
look-alike forms. Nothing in `preview/` ships.

---

## Notes on the design

**Colour.** Built out from the navy already on the site, plus the warm sunrise tones
that were already in the photography. Amber is reserved for one call to action per
screen — spreading it everywhere is what makes a page look cheap.

**Structure.** The biggest changes are structural rather than cosmetic:

- The homepage now routes visitors to the three topic pages. The current one never
  links to them at all, so they only get found through the nav.
- The Library has a sticky category nav. Thirty-four products on one page needs one.
- Each bundle sits inside its own category instead of getting a separate section with a
  duplicate heading, which is what produced the repetition on the current page.
- Alex's bio moved out of the bottom of the shop page and got a real anchor
  (`/library/#ah-about`), linked from both the nav and the footer.

**Copy.** Tightened, not rewritten. Same offers, same prices, same arguments — the
headline "Real men don't place blame. They create change." and the rest of his voice are
his. Every price was checked against the live store.
