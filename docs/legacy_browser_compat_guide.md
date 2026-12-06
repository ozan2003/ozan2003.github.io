# Legacy Browser Compatibility Guide
Target browsers: Netscape Navigator 3.04 Gold (1996), Internet Explorer 5.5.4807.2300 (2000), Mozilla Firefox 2.0.0.20 (2008)

**Strategy: common-denominator baseline.** Since Netscape 3 has zero CSS support, the only thing all three browsers share is plain HTML. CSS is therefore treated as a progressive enhancement layer for the two browsers that read it (IE5.5, Firefox 2) — written to a subset both of *them* support — while the underlying HTML/table structure must look correct completely unstyled, since that's what Netscape 3 will always show.

---

## 1. Netscape 3.04 — HTML-only era

Netscape 3 predates CSS entirely (Netscape added CSS in v4.0, 1997). There is no stylesheet to target — all presentation must be inline HTML. Treat this browser as a separate deliverable, not a degraded version of your modern site.

### Safe HTML elements/attributes for NS3
- Structure: `<html> <head> <title> <body>`
- Text: `<p> <br> <hr> <h1>-<h6> <b> <i> <tt> <blockquote> <pre>`
- Lists: `<ul> <ol> <li> <dl> <dt> <dd>`
- Links/media: `<a href> <img src alt width height> <map> <area>`
- Layout (this era's *only* layout tool): `<table> <tr> <td> <th>` with `width`, `cellpadding`, `cellspacing`, `border`, `align`, `valign`
- Presentational attributes (since no CSS exists):
  - `<body bgcolor="#0a0a0a" text="#e8e8e8" link="#8fb3ff" vlink="#c5d7ff" alink="#a9c6ff">`
  - `<font color="#e8e8e8" size="1-7" face="Arial, Helvetica">`
  - `<hr size width noshade>`
  - `align="left|center|right"` on `<p>`, `<div>`, `<table>`, `<img>`

### Avoid entirely (unsupported / unreliable in NS3)
- Any `<link rel="stylesheet">` — ignored, harmless to leave in, but does nothing
- `<div>` — technically parsed but has no styling hooks without CSS; use `<table>` for layout structure instead
- Semantic HTML5 elements (`<nav> <main> <header> <footer> <section> <article>`) — unrecognized, browser treats as unknown inline elements (content still displays, just with no semantics/structure — this is actually forgiving degradation)
- Frames technically exist in Netscape 3 but avoid — accessibility nightmare even by period standards
- JavaScript: Netscape 3 has an early, inconsistent JS 1.1 implementation — don't rely on it for anything essential

### Practical approach for NS3
Serve a stripped alternate page (or accept graceful degradation): unstyled HTML with structure via tables, colors via `bgcolor`/`font color`. Given your CSP header blocks `script-src`/inline styles anyway, and your real site's content already degrades to readable structure-only content (this is a *good* accessibility trait, not a failure) — you may choose to just document that NS3 gets plain readable HTML with no color scheme, rather than authoring a parallel table-based layout.

---

## 2. Internet Explorer 5.5 — CSS1 era, Quirks Mode

### Doctype reality
IE5.5 cannot enter "standards mode" no matter what doctype you use — HTML5 doctype standards-mode triggering arrived in IE9. Your `<!DOCTYPE html>` will render in **Quirks Mode** on IE5.5 regardless. Design your CSS assuming Quirks Mode box model (width/height *includes* padding+border) — this is actually closer to modern `box-sizing: border-box` behavior, so it's not necessarily worse for you, just different from standards-mode CSS1.

### CSS1 properties supported (safe to use)
- Color/background: `color`, `background-color`, `background-image`, `background-repeat`, `background-position` — **hex or named colors only**
- Box model: `margin`, `padding`, `border` (and `border-width/style/color` longhand), `width`, `height`
- Text: `font-family`, `font-size` (use `px` or `pt`, NOT `rem`), `font-weight`, `font-style`, `text-align`, `text-decoration`, `line-height`, `letter-spacing`
- Display/layout: `display: block|inline|none`, `float`, `clear`
- Positioning: `position: static|relative|absolute` (NOT `fixed` — unsupported until IE7)
- Lists: `list-style-type`, `list-style-position`
- Pseudo-classes: `:link`, `:visited`, `:hover` (partial — inconsistent on non-`<a>` elements), `:active`
- Pseudo-elements: `:first-letter`, `:first-line`

### CSS features that WILL silently fail (rule dropped, not degraded)
| Feature | Why it fails |
|---|---|
| `:root` | Selector doesn't exist until CSS3 (Selectors L3, ~2001+ spec, browser support much later) |
| `var(--x)` / custom properties | CSS3 (2015+), completely unrecognized syntax |
| `rem` units | Relative-to-root unit, added CSS3; IE doesn't support until IE9 |
| `:focus-visible` | Doesn't exist until ~2018 |
| `box-sizing` | CSS3 (2004 draft, browser support ~2010+) |
| `color-scheme` | Not a real spec property until 2020 |
| `:nth-child()`, `:not()`, other CSS3 selectors | Selectors L3, unsupported |
| Combinators `>` `~` `+` (adjacent sibling *is* CSS2, actually works in IE5.5 partially — but don't rely on it) | Mixed CSS2/3 support, inconsistent |
| `rgba()`, `hsl()`, gradients, `box-shadow`, `border-radius` | All CSS3, nonexistent |
| Flexbox, Grid | Nonexistent until 2012+/2017+ |

### Practical guideline for your IE5.5 stylesheet
Write a **separate legacy stylesheet** rather than trying to make one file serve both eras:
- Replace every `var(--x)` with its literal hex value
- Convert `rem`/`em`-with-calc to plain `px`
- Drop `:root`, `:focus-visible`, `color-scheme`, `box-sizing` declarations (dead weight, but not harmful if left — they're just ignored)
- Keep everything else — your layout (flexbox-free, table-free, simple block/inline flow) is already close to CSS1-compatible structurally, which is why your lists/spacing render correctly today

---

## 3. Firefox 2.0.0.20 — Gecko, CSS2.1, standards mode

Different generation from the other two — full Gecko engine, real standards-mode rendering with a correct doctype, CSS2.1 support. Most of your current stylesheet works here once `var()` is resolved to literals. What still fails:

| Feature | Firefox 2 status |
|---|---|
| `var(--x)`, `:root` custom properties | Unsupported — landed in Firefox 31 (2014) |
| `rem` units | Unsupported — landed in Firefox 3.6 (2010) |
| `box-sizing` (unprefixed) | Needs `-moz-box-sizing` instead; unprefixed version landed Firefox 29 (2014) |
| `:focus-visible` | Unsupported (2018+) |
| `color-scheme` | Unsupported (2020+) |

Everything else — `position`, `float`, `:hover`/`:visited` on links, `background`, standard box model in standards mode, `line-height`, `text-decoration` — works normally and matches modern behavior closely.

---

## 4. Common-denominator CSS subset (safe across IE5.5 + Firefox 2)

Since Netscape 3 never applies CSS at all, "common denominator" for the CSS layer really means the intersection of **IE5.5 and Firefox 2** — the two browsers that do read your stylesheet. Write to this subset and both will render it correctly:

**Use:**
- Literal hex/named colors only — no `var()`, no `rgba()`/`hsl()`
- `px` or `pt` for sizing — no `rem` (unsupported in both)
- No `box-sizing` at all — IE5.5 lacks it entirely (quirks-mode box model applies by default there anyway), Firefox 2 needs `-moz-` prefix. Simplest fix: don't declare it, and design margins/padding/widths assuming the border-box-like quirks behavior IE5.5 already has, which is close enough to Firefox 2's content-box default that differences are minor at your padding/margin scale
- `:link`, `:visited`, `:hover`, `:active` — supported reliably in both
- Standard `margin`, `padding`, `border`, `background`, `font-family`, `font-size`, `text-align`, `text-decoration`, `line-height`

**Never use (drop from all target CSS):**
- `:root`, `var(--x)` — custom properties, unsupported in both target CSS-reading browsers regardless of the Netscape gap
- `rem`
- `:focus-visible`
- `color-scheme`
- Any CSS3+ selector (`:nth-child`, `:not`, attribute selectors) or combinator beyond basic descendant/child

**Underlying HTML must stand alone:**
Since this subset is only a decorative layer for two of three browsers, the HTML structure (semantic tags degrade gracefully, but layout-critical structure should use tables or simple block flow, not float/flex-dependent layout) needs to look correct with zero CSS applied — that's the actual Netscape 3 baseline, and it's also your fallback if either CSS-reading browser fails to load the stylesheet for any reason.

---

## 5. Quick decision guide

| Browser | Renders | Depends on |
|---|---|---|
| Netscape 3.04 | Plain HTML only | Table/block structure, presentational attributes if you want color at all |
| IE 5.5 | HTML + common-denominator CSS | Same HTML, one shared stylesheet written to the IE5.5∩Firefox2 subset above |
| Firefox 2.0.0.20 | HTML + common-denominator CSS | Same HTML, same shared stylesheet |

One HTML document, one CSS file (the reduced subset), used by all three — IE5.5 and Firefox 2 apply it, Netscape 3 ignores it and falls back to unstyled HTML, which is fine as long as the HTML alone reads correctly. This replaces the earlier "separate legacy stylesheet" plan — you don't need per-browser CSS forks, just one conservative sheet plus HTML that degrades cleanly with no CSS at all.
