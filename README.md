# TenThirty™ — website

The studio site, compiled from Photoshop boards. Three pages, a small admin, and
a local server that is also the admin's backend.

```
tenthirty-v2/
├── index.html          home — hero, featured projects, approach deck, about teaser, contact
├── about.html          about — services, statement, capabilities, contact form
├── projects.html       all projects
├── admin.html          add/edit projects and upload media
├── serve.py            local server + the admin's three API routes
├── README.md           this file
├── MEASUREMENTS.md     the running log: every number, every judgement call
├── assets/
│   ├── css/site.css    one stylesheet, sectioned to match MEASUREMENTS
│   ├── js/             site.js (bar, deck) · projects.js · contact-form.js
│   ├── fonts/          BDO Grotesk Regular + Bold, Meno Banner (stand-in)
│   ├── img/            traced artwork and page imagery
│   └── media/          project photography and video (42 files)
├── content/
│   ├── projects.json   the project data — the only file the admin writes
│   └── projects-data.js  generated mirror of it, so file:// works
├── source/             the Photoshop boards everything was measured from
│                       (*-superseded-* are the ones later cuts replaced)
└── tools/              trace.py · verify_trace.py · psd_layer.py
                        psd_compose.py · cut_bands.py
```

## Running it

```bash
cd tenthirty-v2 && python3 serve.py
```

→ site on `http://localhost:8932`, admin on `http://localhost:8932/admin.html`

It also works **double-clicked** — `content/projects.json` is mirrored to
`content/projects-data.js`, which a `file://` page can load where it cannot
fetch JSON. `serve.py` rewrites that mirror on every save and at start-up.
Keep every href relative for the same reason: a root-relative `/` resolves to
`file:///` when the page is opened straight off the disk. Both wordmarks — the
bar's and the footer's — point at `index.html`.

## The grid

Seven columns, 40px gutters, 100px margins, on a 1460px board. Set once in
`:root` (`--grid-margin`, `--grid-gutter`, `--gcol`, `--edge`) with `.shell`,
`.grid` and `.gridbox` helpers. A placed element sets `--c` (columns in) and
`--s` (columns spanned); the arithmetic lives in one rule.

The boards were **not** drawn on this grid — anchors sat 4–75px off — so
adopting it moved things. Every move is recorded in MEASUREMENTS §00. Traced
artwork follows one rule: snap to a column span when within 5% of one,
otherwise keep the drawn width and put only the left edge on a column.

## Content

`content/projects.json` is the only file the admin writes; edit it through
`admin.html` rather than by hand. Each project carries a `media[]` reel — the
first item is the cover, the rest open in the gallery — plus a plain-text
`description` used as the case study.

Currently 4 projects: Amami, ClientCore, 101 Street, BAB Hospitality.

Backups of the last 20 saves are kept in `content/.backups/`.

## Deploying

It is a static site — copy the folder to any host. `serve.py`, `source/` and
`tools/` are not needed in production, but `content/projects-data.js` **is**:
it is what makes the pages work without the server. Regenerate it by running
`serve.py` once after any hand-edit of the JSON.

## What still needs you

1. **Fenway Banner Variable.** The studio's display serif, in two widths —
   *CompressedLight* everywhere and *ExtraCondensedLight* for the About contact
   heading. There is no font file here, so every line set in it is a pixel-trace
   in `assets/img/`. Traces are exact but frozen: changing that copy means
   re-tracing. It also means project names, which are live data, fall back to a
   stand-in that reads about 80% too wide. **A web licence fixes all of it at
   once — this is the biggest thing outstanding.**
2. **BDO Grotesk Medium.** Every paragraph on the About board is set in it; only
   Regular and Bold were supplied, so body copy falls back to Regular — a little
   light, and it wraps differently. The `@font-face` is written and commented in
   `site.css`; drop `BDOGrotesk-Medium.otf` into `assets/fonts` and uncomment.
3. **Two sentences are missing punctuation**, and the PSD renders them that way,
   so this is the source rather than the build:
   * "…before a single visual gets made every decision rooted in research…"
   * "…through rollout  digital, physical, every touchpoint  so the debut lands…"

   An em-dash in each is the obvious fix, but it is your copy.
4. **The hero board now carries a scrim, and the build ships it 15% deeper.**
   `hero.psd`'s `Layer 2` is flat black at 117/255 (.4588). At the board's own
   1435 × 819 that holds every line over its contrast floor with almost nothing spare —
   the lime "TenThirty™" measures 3.01:1 against a floor of 3 — and it holds *only*
   there: `cover` puts a different part of the picture behind the type at every other
   aspect, and at 1920 × 1080 the lime is 2.98, at 1440 × 1000 the eyebrow is 4.30
   against 4.5. `--scrim` ships at **.53**, the smallest flat value that clears every
   size measured. Set it to `.4588` for the board exactly. The same 3.01 is why the
   **hero parallax is gone** — sliding the picture under fixed type breaks the scrim
   at about 50px of travel, and the board's top-aligned framing leaves no room to
   travel in the usual direction anyway. MEASUREMENTS §02.

5. **The type is about 5% small, on every page.** Each board's text layers carry
   `HorizontalScale 1.05` — which MEASUREMENTS §02–§07 read as a leftover
   horizontal stretch and deliberately did not reproduce. They also carry
   `VerticalScale 1.05`, on all nine files, so it is a **uniform 105% scale**:
   the type is simply 5% larger than the point size Photoshop reports. It
   explains the nav CTA that "measures 21pt, not 20", the hero eyebrow's 5.0%,
   and both labels named 48 @2x that measure 25. Nothing has been rescaled —
   it moves every number in MEASUREMENTS and it is your call. See §08.
6. **Social links are placeholders** (`href="#"`) in the footer and on the About
   page. Real Instagram and LinkedIn URLs needed.
7. **The footer sits on its own grid.** Its board is seven columns like the rest of
   the site, but on 50px margins and 20px gutters where the page grid computes to
   98.29 / 39.31 — so the footer overhangs every other left and right edge by 48.3px
   at 1435. Built as drawn, as asked; `--foot-margin` / `--foot-gutter` are the two
   tokens to point at the page grid if you want it snapped. It is also the only
   section built at the source's true size, since its runs only fit at their named
   size × 1.05 — see item 5. Its board has now arrived three times; the current one
   is `1435 × 358.5` and the earlier two are parked as `source/footer-superseded-*`.
8. ~~`#journal` goes nowhere.~~ **Resolved** — the current footer board drops Journal
   from the sitemap, so nothing links to it any more.
9. **The homepage now carries the phone and address three times over** — footer,
   the new Let's Talk block, and the About page's contact block. Say if the new
   block should keep only the link.
10. **The Approach board carries a leftover text layer, and it now shows.** The fifth
   board (2026-08-28) has a layer named `10:30 Make It Tick` parked at (776, 3368) —
   phase 03's sub-heading, set in a black grotesque, sitting near the foot of **phase
   01**. On the previous board it was black ink on black photograph and invisible; the
   new, lighter picture puts it on a ground of 1–37 of 255 and it reads plainly. **The
   build removes it** — rebuilt from the layers underneath, so the photograph is intact
   with no patch — but it looks like a mistake in the file rather than a decision, so
   it is worth fixing at source on the next export. Nothing else on the board is a stray.

   The section is otherwise one photograph, as the fourth board made it: every band is
   the picture, headings white, sub-headings and copy lime. **Every mark is drawn live
   now**, the numerals and "Our Approach" included, so the slices are pure photograph and
   the picture runs edge to edge instead of sitting in a 1460 box on black. Re-cut the
   slices with `python3 tools/cut_bands.py source/approach.psd` (add `--verify` to print
   the reconstruction error against the board; it should stay under 1 of 255).

   One consequence worth knowing: because the numerals are no longer part of the picture,
   `cover` crops the photograph independently of them, so a numeral no longer sits over
   exactly the part of the frame the board put it on. That is the trade for the full
   bleed, and it is the same thing the mobile layout has always done.
11. **The About page has no animation.** It was asked for with "some cool
   animation" and nothing moves on it yet beyond the bar and the usual hovers.
12. **The photography is stock, and nothing credits it.** The homepage hero is
   `mathias-reding-JU6rsOrTPfc` on Unsplash; the Approach board is two more Unsplash
   frames (`angelo-abear-Rg7EvNm2cu4`, `mahmoud-gad-DcRNYqiRRJU`); the About teaser and
   the What we offer hero are both `pexels-hoodzie-16062768`. Neither Unsplash nor
   Pexels requires attribution but both ask for it.
13. **The client logo row runs off the board, and it may be meant to.** The new What we
   offer board draws four equal cells starting at x 49; four at the drawn size need
   1556 and the board is 1460, so BAB Hospitality is cut about 60% through. That is
   reproduced as drawn — but a logo cut in half reads like a bug rather than a
   decision, and an evenly-spaced row that continues past the edge is what a marquee
   looks like. **Say whether it should scroll, fit four to the width, or stay cut.**
   Below 1200 it already wraps to a grid and shows every logo whole.
14. **Two things in the new board's copy.** The hero paragraph is set as
   "a creative ag`ency" — there is a stray backtick in the middle of the word, which
   the build spells "agency". And "Brand Experience" is gone from the service rows
   (the board now has two, not three) while its **capability column stays**; if the
   service was dropped rather than just the row, that column should go too.

## Notes worth keeping

* **There is a button now, and it is a component.** `source/button.psd` draws one pill
  in two states — black ground, lime label; exactly inverted on hover — and `.btn` in
  `site.css` is it: **130 × 49.5 at 20px on −0.01em tracking**, a 23.8px corner (not a
  full pill; one would need 49.5) and **no edge**. Only the width follows the label —
  View All 126.2, About Us 139.4, Let's Create 162.0 — so a longer string stretches the
  pill horizontally and nothing else moves. Everything but the edge is in `em` of the
  label, so a section can set a smaller size and keep the board's proportions. It
  replaced the text links on the homepage's **View All**, **About Us** and **Let's
  Create**; the bar, the footer and the project names still use the flip.

  Two things to know. The **tracking is the studio's, not the file's** — the layer
  records 0 and −10 is what was asked for and what ships. And because the palette is two
  colours and two of the three grounds are made of them, one state's fill is the paper:
  with no edge the pill would *disappear* rather than flatten. So a hairline is put back
  on exactly those two — lime on `.projects__all`, black on `.talk__cta` — each in the
  colour of the state that still reads, so it only ever shows in the state that needs
  it. `.about__cta` sits on the photograph and takes none. `--btn-edge:transparent`
  everywhere gives the board exactly. MEASUREMENTS §09.

* **The contact form has no server.** Send composes a `mailto:` to
  create@itstenthirty.com — the honest fit for a static site. Swapping in a real
  form service is one line: `ENDPOINT` at the top of `assets/js/contact-form.js`.
* **The Approach deck's pace** is two constants in `site.js` — `SCREENS` (how
  many viewport-heights each panel gets) and `HOLD` (how much of that it sits
  still for). Nothing else needs changing to make it faster or slower.
* **The bar carries its own ground now.** At the top of a page it has none — the
  ink flips instead, from a `data-ink` each section declares — and below the top it
  takes a solid black band with white ink. That is what makes it readable over the
  Approach deck's white paper and over Let's Talk's lime, where white type on
  nothing measured 1.00:1 and 1.44:1. Adding a section means giving it
  `data-ink="light"` (dark ground) or `"dark"` (light ground); nothing else.
  MEASUREMENTS §01, "The bar's ground, and its ink".
* **Bump `?v=` in the three HTML files** whenever `site.css` or the scripts
  change, or a browser that ignores the no-store header will serve the old one.
  It is at `v=46`.
* **Imagery cut from a board is generated, not hand-exported.** `tools/psd_compose.py`
  composites a PSD's layer stack with chosen layers left out, which is how a mark that
  the build draws live gets taken OUT of the picture behind it — the real ground comes
  back rather than being patched over. It is exact on these boards (max |Δ| under one
  level of 255, checked on a collar around every box). `tools/cut_bands.py` drives it
  for the Approach slices: `python3 tools/cut_bands.py source/approach.psd`, plus
  `--verify` to print the reconstruction error. The About teaser and the What we offer
  hero plate are cut the same way.
* **`MEASUREMENTS.md` is the real documentation.** Every number in the build is
  derived there, with the reasoning and the places where the PSD and the build
  deliberately differ. Read it before changing any measured value.
