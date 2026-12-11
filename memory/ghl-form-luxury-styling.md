---
name: ghl-form-luxury-styling
description: How to restyle a GoHighLevel form to look luxurious and match the Moderne Muse brand
tags: [gohighlevel, form, css, branding, moderne-muse]
updated: 2026-12-11
---
- Brand palette: cream #F5F2EC / card #FBF9F5, charcoal #1A1816, bronze #A8895A, muted text #7D756A, border #CFC6B6/#E4DDD0. Fonts: Bodoni Moda (headings), Jost (body).
- GHL forms are iframes: the site's fonts do NOT load inside. Add a Google Fonts @import at the top of the form's Custom CSS.
- Where: Sites > Forms > Builder > Styles tab > Custom CSS box. Set bg/width in native settings first.
- Builder inline styles often win: add !important to rules.
- Luxe recipe: card with thin border + 2px bronze top line; centered serif headline; small UPPERCASE letter-spaced labels (11px, .18em); line-only inputs (bottom border, no radius); full-width uppercase button (12px, .24em) that turns bronze on hover; muted small consent text; muted burgundy #8A3B3B errors; mobile padding tweak.
- Copy matters: headline "Request an Invitation", button "Submit Request", 4-5 fields max, styled thank-you message.
- Embed: same cream section bg, iframe border 0, width 100%, auto-height on. Test mobile, blank-submit errors, real submit. If a rule fails, Inspect element for the real class name (varies by form version).
- Not verified: user's actual site URL (search found other "Modern Muse" brands); ask user for it to match exact colors.
- Click path: Sites > Forms > Builder tab > open form > Styles (paint-roller) tab > set Form Background/Width/Font > scroll to Custom CSS > paste > Save > Preview. Then Integrate tab > copy embed code > paste in website Custom Code/HTML element. UI labels may shift between GHL versions.
