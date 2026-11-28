"""Draws the home-screen icons (Omi in a yellow sou'wester on a sea-blue tile)."""
from PIL import Image, ImageDraw
import os
S = 1024
img = Image.new('RGB', (S, S))
d = ImageDraw.Draw(img)
for y in range(S):  # sea gradient
    t = y / S
    d.line([(0, y), (S, y)], fill=(int(10 + 20 * t), int(52 + 90 * t), int(66 + 80 * t)))
for i in range(5):  # waves
    y = 760 + i * 52
    for x in range(-60, S + 60, 120):
        d.arc([x, y - 30, x + 120, y + 30], 200, 340, fill=(230, 245, 242), width=8)
Y, YD, SKIN = (245, 183, 0), (168, 123, 0), (247, 205, 164)
cx = S // 2
d.ellipse([cx - 230, 840, cx + 230, 900], fill=(5, 30, 38))                       # shadow
d.polygon([(cx - 200, 860), (cx - 170, 560), (cx + 170, 560), (cx + 200, 860)], fill=Y, outline=YD)  # coat
d.rounded_rectangle([cx - 200, 540, cx + 200, 870], 120, fill=Y, outline=YD, width=14)
d.line([(cx, 600), (cx, 860)], fill=YD, width=10)
for by in (650, 740): d.ellipse([cx - 50, by, cx - 26, by + 24], fill=YD)
d.ellipse([cx - 190, 250, cx + 190, 630], fill=SKIN, outline=(201, 148, 106), width=10)  # face
d.ellipse([cx - 300, 300, cx + 300, 400], fill=Y, outline=YD, width=14)                   # hat brim
d.chord([cx - 175, 110, cx + 175, 470], 180, 360, fill=Y, outline=YD, width=14)          # hat crown
d.rectangle([cx - 160, 285, cx + 160, 330], fill=Y)
for ex in (-70, 70): d.ellipse([cx + ex - 24, 440, cx + ex + 24, 488], fill=(29, 42, 46))
for ex in (-120, 120): d.ellipse([cx + ex - 34, 505, cx + ex + 34, 545], fill=(242, 154, 138))
d.arc([cx - 70, 470, cx + 70, 580], 20, 160, fill=(29, 42, 46), width=14)
out = os.path.join(os.path.dirname(__file__), '..', 'assets')
for n in (180, 192, 512):
    img.resize((n, n), Image.LANCZOS).save(os.path.join(out, f'icon-{n}.png'))
print('ok')
