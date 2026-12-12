---
name: studio-product-shot
description: Turn a phone photo of a product into a square studio store shot (first done on a laptop, 2026-12-12)
tags: [photo, retouching, product, ecommerce]
updated: 2026-12-12
---
User's rule for this series: studio look first, every other fix sits on top.

## What worked (Python + OpenCV, real pixels only, no AI redraw)
1. White balance from a white wall in the frame.
2. Hand-traced polygon cutout (dark product on dark cloth).
3. Mild gamma lift, a bit more on the screen. Remove dust on plain areas only.
4. Product was cut off at top and bottom: rebuilt the lid edge and front of base with flat fills. Always tell the user.
5. Level about 1 degree. Near-white seamless backdrop, contact + soft shadow, 2000x2000 JPEG.

## Next time
- Ask for the whole product in frame with space around it.
- If a form asks for a photo of a real working setup, say a studio cutout does not show the setup.

## Search done
Firecrawl: "ecommerce product photo requirements square white background 2000px shadow retouching" (excerpts only, no spec confirmed).

Skill: ../.claude/skills/studio-product-shot/SKILL.md
