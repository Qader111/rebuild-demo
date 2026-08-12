# Product catalogue

Scraped from `thealexhitchins.com` and `alexhitchins.store` on 2026-08-12. This is the
source of truth for every "Get it" link in `pages/`. `data/catalog.json` holds the same
data in machine-readable form.

Every link is built as `https://alexhitchins.store/shop/{uuid}` — the same store the
current site already sends buyers to. No new store or checkout was created. **All 34
links below were verified as returning HTTP 200 on 2026-08-12.**

---

## Two of Alex's books are currently unbuyable from his own Library page

This turned up while verifying links, and it is the most valuable thing in this document.

Two titles exist **twice** in the Beacons store under different ids. The current live
site links to one copy from the homepage and the *other* from the Library page — and the
Library copy is dead:

| Title | Linked from Library today | Status | Linked from homepage today | Status |
|---|---|---|---|---|
| You Lost Everything. Now What? | `6cd07085-…` | **HTTP 500** | `f0edd289-…` | 200 OK |
| She Cheated. Now What? | `96008596-…` | **HTTP 500** | `fc33b08b-…` | 200 OK |

So a visitor who browses the Library — the page built for buying — and clicks either of
those two books hits a server error instead of a checkout. Both are flagship products in
the "Now What?" series, and both are the featured product on a topic landing page.

**This build points every link at the working listing.** Alex should also delete the two
dead listings on the Beacons side so nothing else can pick them up again.

---

| Title | Price | Cover file | Store id (`alexhitchins.store/shop/…`) |
|---|---|---|---|
| You Lost Everything. Now What? | $9.99 | `you-lost-everything.webp` | `f0edd289-4829-420b-986e-6852745654f0` |
| She Cheated. Now What? | $9.99 | `she-cheated.webp` | `fc33b08b-d7a8-4dbc-bd26-2af55da835db` |
| She Stopped Loving You. Now What? | $9.99 | `she-stopped-loving-you.webp` | `af0a8a95-9702-4e10-9e79-c5376c853959` |
| The Jim Crow You Won't Let Go | $14.99 | `jim-crow.webp` | `4afdd1b8-6193-4df6-9435-a9eef39e5c95` |
| Nobody's Coming To Save You | $9.99 | `nobodys-coming.webp` | `6ed1d21f-7fba-4f25-b758-5bd55ca63a76` |
| Start Here | $9.99 | `start-here.webp` | `9a1a1434-3351-46d4-9f95-49a1807bc04a` |
| The Five Laws That Build Better Adults | $9.99 | `five-laws.webp` | `13d09c2b-95b9-4184-9c2d-51290432cbbc` |
| The Builder's Bundle | $34.99 | `builders-bundle.webp` | `ccf96c41-2ad2-4487-a093-55ebd2fc53c5` |
| The Rebuild Blueprint | $0 | `rebuild-blueprint.webp` | `a153d2d4-fed0-42ef-99a6-90156ff74cb7` |
| 5 Mistakes That Cost Men Respect | $0 | `5-mistakes.webp` | `3fca35e9-35ac-435e-87f9-58cf415fe99a` |
| Hold The Line | $9.99 | `hold-the-line.webp` | `2cab3db7-73a9-4272-acb9-475d9c5b07f0` |
| Read The Room | $9.99 | `read-the-room.webp` | `4ceac9aa-1c05-4fc5-9bf2-2db8f957d16b` |
| Zero Tolerance | $9.99 | `zero-tolerance.webp` | `0296d64c-6a2a-4b1e-b327-ba9a3f3e220f` |
| Response Manual | $9.99 | `response-manual.webp` | `45ab9490-4c24-441d-9a76-ad4abf7fa3b0` |
| Chosen On Purpose | $9.99 | `chosen-on-purpose.webp` | `89d0e9dd-4db7-46f6-bdb4-5b1eb1af1f42` |
| The Complete Standards Series | $29.99 | `standards-series.webp` | `a7437ec2-2c9f-4dfd-8b90-91900f1f8ad5` |
| There Is No Benefit For A Man To Get Married... Prove Me Wrong | $9.99 | `no-benefit.webp` | `cde7e71a-f248-4e59-b96d-217d89104c90` |
| Marry Smart | $9.99 | `marry-smart.webp` | `e6ab4161-82b4-44c9-9672-4e4357b16069` |
| After Commitment | $9.99 | `after-commitment.webp` | `8798d3d4-0273-4d90-b0a5-77a44b9932af` |
| The Reality Before Commitment: Complete Bundle | $19.97 | `before-commitment-bundle.webp` | `6b9b79aa-10b3-4401-a8fc-c9d338ea3b36` |
| Before You Ruin Something Good | $9.99 | `before-you-ruin.webp` | `6d5fa4b6-66ef-4fa8-8284-3d6f2f0694e1` |
| When Feelings Lie | $9.99 | `when-feelings-lie.webp` | `c3d156c3-abc2-4b6d-b1a7-5ab83a47b131` |
| Five Years Later | $9.99 | `five-years-later.webp` | `ad90a618-1a0a-4ed7-9b75-896a64ba6fa4` |
| The Decisions You Can't Undo Series | $19.99 | `decisions-bundle.webp` | `7dc986ef-f77e-4070-b548-365c30928a95` |
| What He's Actually Looking For | $9.99 | `actually-looking-for.webp` | `b4f8a7a2-d41a-4c81-a6ee-ddf425b267a3` |
| What Makes Him Stay | $9.99 | `makes-him-stay.webp` | `57318aae-bd4d-4cda-b05c-bdd2dae6025b` |
| What He Wants To Build With You | $9.99 | `wants-to-build.webp` | `26936a7b-222b-4c7a-bf79-aeab7f2e61a6` |
| The Complete What He's Not Telling You Series | $19.97 | `not-telling-you-bundle.webp` | `c051d9eb-231a-4b3b-a6be-31683bdc7f24` |
| Broken Before You Rise | $9.99 | `broken-before-you-rise.webp` | `db2da0ba-49ab-43fa-a756-8b98defc8726` |
| Rewired Man | $9.99 | `rewired-man.webp` | `eb90881d-baa0-4cd6-bedc-f3d70d960590` |
| The Fatherless Generation | $9.99 | `fatherless-generation.webp` | `ccce6b75-ea2c-4f46-895a-31bcab578490` |
| The Masculine Resurrection | $9.99 | `masculine-resurrection.webp` | `3aae6654-8915-4405-8988-79d0ca62a5a8` |
| The Man You Were Made To Be | $9.99 | `man-you-were-made.webp` | `600ca11e-b12d-47d4-806a-21c51fee21fe` |
| The Invisible Chain Series: Complete 5-Book Bundle | $29.97 | `invisible-chain-bundle.webp` | `75835fa4-2caf-4949-a960-b9eb08462ea0` |

---

## Four products the current Library omits

Alex sells these, but the live Library page doesn't list them: **Nobody's Coming To Save
You**, **Start Here**, **The Five Laws That Build Better Adults**, and **The Builder's
Bundle**, plus both free guides. All are included in this build.

## Covers

`assets/images/covers/` — 400×600 WebP for single titles, 600×600 for bundles and the
free guides. The originals were square with black letterboxing baked in; that has been
cropped out so the covers sit flush in the card grid.
