"""Draws the home-screen icons: Granny Omi (brown hair in a bun, round glasses,
raspberry cardigan) on a sea-blue tile. Same shapes as the #omiSym SVG in index.html."""
from PIL import Image, ImageDraw
import os

S, SS = 1024, 2048                       # draw at 2x, then downsample for smooth edges
img = Image.new('RGB', (SS, SS))
d = ImageDraw.Draw(img)
for y in range(SS):  # sea gradient
    t = y / SS
    d.line([(0, y), (SS, y)], fill=(int(10 + 20 * t), int(52 + 90 * t), int(66 + 80 * t)))
for i in range(5):  # waves
    y = 1520 + i * 104
    for x in range(-120, SS + 120, 240):
        d.arc([x, y - 60, x + 240, y + 60], 200, 340, fill=(230, 245, 242), width=16)

K, CX, CY = 34, SS / 2, SS / 2 - 40   # symbol units -> pixels; symbol y=-20 sits near the centre
P = lambda x, y: (CX + x * K, CY + (y + 20) * K)
W = lambda w: max(1, int(w * K))

def quad(p0, c, p1, n=24):
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * c[0] + t * t * p1[0],
             (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * c[1] + t * t * p1[1]) for t in (i / n for i in range(n + 1))]

def path(start, *segs):
    """segs: (ctrl, end) for a quadratic curve, or (end,) for a line. Units are symbol units."""
    pts, cur = [start], start
    for s in segs:
        pts += quad(cur, s[0], s[1])[1:] if len(s) == 2 else [s[0]]
        cur = s[-1]
    return [P(*p) for p in pts]

def circle(x, y, r, fill, outline=None, w=0):
    (a, b), (c, e) = P(x - r, y - r), P(x + r, y + r)
    d.ellipse([a, b, c, e], fill=fill, outline=outline, width=W(w) if outline else 0)

def shape(pts, fill, outline, w):
    d.polygon(pts, fill=fill)
    d.line(pts + [pts[0]], fill=outline, width=W(w), joint='curve')

INK, SKIN, SKIN_D = (29, 42, 46), (247, 205, 164), (201, 148, 106)
HAIR, HAIR_D = (122, 74, 42), (79, 47, 26)
CARDI, CARDI_D = (200, 80, 107), (140, 47, 71)
GOLD, GOLD_D = (245, 183, 0), (168, 123, 0)

(a, b), (c, e) = P(-14, 0), P(14, 6)
d.ellipse([a, b, c, e], fill=(5, 30, 38))                                                   # shadow
shape(path((-11, 2), ((-12.5, -16), (0, -16.5)), ((12.5, -16), (11, 2))), CARDI, CARDI_D, 1.2)  # cardigan
d.line([P(0, -15.5), P(0, 1)], fill=CARDI_D, width=W(1))
shape(path((-5, -16), ((0, -11.5),), ((5, -16),)), (255, 246, 232), (217, 201, 174), .6)       # collar
for x, y in [(-5, -15.6), (-3.33, -14.32), (-1.67, -13.55), (0, -13.3), (1.67, -13.55), (3.33, -14.32), (5, -15.6)]:
    circle(x, y, .8, (255, 250, 240), (201, 185, 154), .4)                                    # pearls
circle(0, -7, 1, GOLD); circle(0, -2.5, 1, GOLD)
d.line(path((8.5, -6), ((11.5, -12), (14.5, -6))), fill=GOLD_D, width=W(1.1), joint='curve')   # bag handle
(a, b), (c, e) = P(7.5, -6.5), P(15.5, 0)
d.rounded_rectangle([a, b, c, e], radius=W(1.6), fill=GOLD, outline=GOLD_D, width=W(1))      # handbag
circle(0, -36.5, 5.2, HAIR, HAIR_D, 1.1)                                                      # bun
d.line(path((-3, -38), ((0, -40), (3, -38))), fill=HAIR_D, width=W(.7), joint='curve')
circle(0, -25, 10, SKIN, SKIN_D, 1)                                                           # face
shape(path((-11, -24), ((-13.8, -26.5), (-12, -29)), ((-13, -33), (-8.5, -34)), ((-6, -37), (-2.5, -35.5)),
           ((0, -37.5), (2.5, -35.5)), ((6, -37), (8.5, -34)), ((13, -33), (12, -29)), ((13.8, -26.5), (11, -24)),
           ((10.2, -27.5), (6.5, -29.5)), ((2, -27.5), (-1.5, -30.5)), ((-6, -28), (-9, -28.5)),
           ((-10.5, -26.5), (-11, -24))), HAIR, HAIR_D, 1.1)                                  # hair: short curly set
for ex in (-4, 4):
    circle(ex, -23.5, 3.1, (250, 228, 205), INK, .9)                                          # glasses
    circle(ex, -23.3, 1.15, INK)
d.line(path((-.9, -23.8), ((0, -24.6), (.9, -23.8))), fill=INK, width=W(.8), joint='curve')
for sx in (-1, 1):                                                                            # laughter lines
    d.line([P(sx * 7.5, -24.4), P(sx * 8.7, -25.2)], fill=SKIN_D, width=W(.6))
    d.line([P(sx * 7.5, -22.8), P(sx * 8.7, -22.3)], fill=SKIN_D, width=W(.6))
for ex in (-7, 7):
    circle(ex, -19.2, 1.9, (243, 170, 150))                                                   # cheeks
d.line(path((-3.2, -18.8), ((0, -16), (3.2, -18.8))), fill=INK, width=W(1.3), joint='curve')  # smile

img = img.resize((S, S), Image.LANCZOS)
out = os.path.join(os.path.dirname(__file__), '..', 'assets')
for n in (180, 192, 512):
    img.resize((n, n), Image.LANCZOS).save(os.path.join(out, f'icon-{n}.png'))
if os.environ.get('ICON_PREVIEW'):           # optional full-size copy for checking by eye
    img.save(os.environ['ICON_PREVIEW'])
print('ok')
