---
name: studio-product-shot
description: Turn a phone photo of a product into a square studio store shot (first done on a laptop, 2026-12-12)
tags: [photo, retouching, product, ecommerce]
updated: 2026-12-12
last used: 2026-12-12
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

## Step 2: white background marketplace version (2026-12-12)
- Reused the step 1 cutout (series rule: each fix builds on the studio look).
- Background exactly 255 (check corner pixels). Soft contact shadow under the base only.
- Added fine grain to rebuilt areas so they match the real surface.
- Exports: square 2000x2000 (product about 88% of frame) and wide banner 2400x1000.
- Color cannot be matched to the real item from one photo; ask the user to compare by eye.
- Flag anything on a laptop screen (forms, taskbar) before it goes on a public listing.

## Step 3: lifestyle scene (2026-12-12)
- Brand used: RevenueSync (mortgage, real estate, service-business buyers): warm oak desk, window light from the left, coffee cup, navy notebook with brass pen, potted plant.
- Canva generate-image was out of credits. Built the scene free with Blender as a Python module (`pip install bpy`): camera matched to the photo with cv2.solvePnP on the four base corners, invisible laptop stand-in for shadows, depth of field, then the real cutout composited on top. 1600px, 48 samples took about 7 minutes on 2 CPU cores.
- Replaced the screen (it showed a job application) with a RevenueSync wallpaper.
- Contact shadow added in OpenCV under the base.

## Step 4: color match (2026-12-12, laptop photo)
- Measured cast on the original: mild blue (white wall RGB 178,183,186); the screen alone read warm.
- Fix: channel gains R 1.025, G 1.00, B 0.983; exposure x1.12 (about +0.35 EV); soft highlight rolloff above 215; saturation unchanged. Screen only: R 0.94, B 1.055.
- Highlights were barely clipped (0.07%), so nothing real to recover.
- Lenovo calls the LOQ chassis finish "Luna Grey" (product page). No official color value found, so the match is judged by eye.
- Next shots: one light (window), room lights and night light off, white paper in first frame, lock white balance (start near 5500K) and exposure.

## Step 5: six-image listing set (2026-12-12)
- Order: 1 main on white (no text), 2 screen + specs, 3 size with A4 for scale, 4 ports, 5 keyboard detail, 6 condition + included.
- Doc: https://claude.ai/artifact/SExppAQFZ3Qo7R9Ao2thLF
- Blur serial numbers, device IDs and QR stickers; never erase scratches on a used item.
- Canva connector no longer available this session.
- Search: Shopee cover rules (berrys.io, third party), Meta catalog image specs, Carousell LOQ listings (text only; competitor photos not viewed).
