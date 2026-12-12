---
name: studio-product-shot
description: Use when the user uploads a product photo and wants a studio-style, square, store-ready version.
---
1. Look at light, shadows, background, color cast, angle, and whether the product is cut off.
2. Edit the real pixels (OpenCV). Never let a model redraw the product or its text.
3. White balance from a neutral surface. Gentle exposure lift.
4. Cut out the product (polygon or rembg). Check the outline on an overlay.
5. Level, place on a near-white seamless backdrop, add contact and soft shadow, square crop, 2000x2000.
6. Look at the result, fix seams, then deliver.
7. Say what was rebuilt. Keep true colors.
8. Marketplace white: background 255, contact shadow only, export square 2000x2000 and banner 2400x1000, verify corner pixels.
9. Check what a screen shows before a public listing.
10. Lifestyle scene: match camera with solvePnP, render props and shadows in bpy (or an image model for the empty backdrop only), composite the real cutout, replace private screen content.
scripts/scene.py and scripts/comp.py are the worked example; corner points and output paths are specific to the first photo.
