# Contact Form 7 — the four forms

All four forms email the site owner directly through WordPress's own `wp_mail()`.
There is no Mailchimp, ConvertKit, or any other external mailing service involved.

**How these get onto a page.** The form markup lives in Contact Form 7's own admin
screen (*Contact → Add New*), not in an Elementor HTML widget. Each page file marks
its position with a comment like:

```html
<!-- ELEMENTOR: Shortcode widget → [contact-form-7 id="NEWSLETTER"] -->
```

Wherever you see one of those, add an Elementor **Shortcode** widget at that exact
spot and paste the shortcode CF7 gives you after saving the form. This is the one
place in the build that isn't an HTML widget — worth knowing before you go hunting
for a `<form>` tag that isn't there.

CF7 lets you write your own markup around its field tags, so the forms below carry
the same `ah-` classes as everything else and are styled by `global.css`.

---

## 1. Newsletter

Used twice on Home and Library, and in the footer. One form, one shortcode, three
placements.

**Form tab:**

```html
<div class="ah-form ah-form--inline">
  <div class="ah-form__row">
    <div class="ah-form__field">
      <label class="ah-u-visually-hidden" for="ah-news-email">Email address</label>
      [email* your-email id:ah-news-email placeholder "Your email address"]
    </div>
    [submit class:ah-btn class:ah-btn--accent "I'm Ready To Build"]
  </div>
  <p class="ah-form__note">No spam. Unsubscribe whenever you want.</p>
</div>
```

**Mail tab:**

- **To:** the owner's address
- **From:** `The Alex Hitchins Experience <wordpress@yourdomain.com>` — must be an
  address at the site's own domain or it will fail SPF and land in spam
- **Subject:** `New subscriber: [your-email]`
- **Message body:** `New mailing list signup: [your-email]`

---

## 2. Lead Magnet A — The Rebuild Blueprint

**Form tab:**

```html
<div class="ah-form ah-form--inline">
  <div class="ah-form__row">
    <div class="ah-form__field">
      <label class="ah-u-visually-hidden" for="ah-lma-email">Email address</label>
      [email* your-email id:ah-lma-email placeholder "Your email address"]
    </div>
    [submit class:ah-btn class:ah-btn--primary "Send It To Me"]
  </div>
  [hidden guide "The Rebuild Blueprint"]
</div>
```

**Mail tab:** as above, subject `Free guide request: [guide]`.

**Mail (2) tab** — tick "Use Mail (2)" to auto-reply with the guide:

- **To:** `[your-email]`
- **Subject:** `Your copy of The Rebuild Blueprint`
- **File attachments:** upload the PDF to `wp-content/uploads/` and reference it, or
  put a download link in the body.

---

## 3. Lead Magnet B — 5 Mistakes That Cost Men Respect

Identical to Lead Magnet A, with `id:ah-lmb-email` and
`[hidden guide "5 Mistakes That Cost Men Respect"]`.

Keeping these as two separate forms rather than one shared form means the hidden
`guide` field, the auto-reply attachment, and the CF7 submission log all stay
distinct per magnet — which is what you want when measuring which one converts.

---

## 4. Contact

**Form tab:**

```html
<div class="ah-form">
  <div class="ah-form__row">
    <div class="ah-form__field">
      <label class="ah-form__label" for="ah-c-name">Name</label>
      [text* your-name id:ah-c-name]
    </div>
    <div class="ah-form__field">
      <label class="ah-form__label" for="ah-c-email">Email</label>
      [email* your-email id:ah-c-email]
    </div>
  </div>
  <div class="ah-form__field" style="margin-top:.75rem">
    <label class="ah-form__label" for="ah-c-msg">Message</label>
    [textarea* your-message id:ah-c-msg]
  </div>
  [submit class:ah-btn class:ah-btn--primary "Send Message"]
</div>
```

**Mail tab:** subject `Website enquiry from [your-name]`, and set
**Reply-To** to `[your-email]` so replying from the inbox goes to the sender.

---

## Deliverability

`wp_mail()` sends through the host's PHP mailer, which many inboxes distrust. If
test submissions land in spam — or never arrive — install **WP Mail SMTP** (free)
and point it at a real mailbox. Budget for needing this; it is the usual outcome on
shared hosting, not an edge case.

**Always send a real test through every form and check the spam folder before
calling this done.** A silently broken signup form on a site that sells things is
the most expensive bug on the list.

## Spam protection

CF7 ships with no spam filter. Add one before launch, or the contact form will
collect junk within days:

- **Akismet** — CF7 integrates natively; add `akismet:author_email` to the email
  field tag, or
- **reCAPTCHA v3** via CF7's Integration tab, which needs no visible widget.
