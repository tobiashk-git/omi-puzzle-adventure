"""Draws the home-screen icons: the Golden Pasty glowing on a sea-blue tile.
Same pasty shape as drawPasty() in index.html (its 220x140 SVG coordinates are reused here)."""
from PIL import Image, ImageDraw, ImageFilter
import math, os

S, SS = 1024, 2048                       # draw at 2x, then downsample for smooth edges
img = Image.new('RGB', (SS, SS))
d = ImageDraw.Draw(img)
for y in range(SS):                      # sea gradient
    t = y / SS
    d.line([(0, y), (SS, y)], fill=(int(10 + 20 * t), int(52 + 90 * t), int(66 + 80 * t)))

K = 8.4                                  # pasty units -> pixels
OX, OY = SS / 2 - 110 * K, SS / 2 - 86 * K
P = lambda x, y: (OX + x * K, OY + y * K)

# warm glow behind the pasty
glow = Image.new('L', (SS, SS), 0)
ImageDraw.Draw(glow).ellipse([SS * .14, SS * .2, SS * .86, SS * .8], fill=200)
glow = glow.filter(ImageFilter.GaussianBlur(170))
img = Image.composite(Image.new('RGB', (SS, SS), (255, 196, 64)), img, glow)
d = ImageDraw.Draw(img)

def quad(p0, c, p1, n=60):
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * c[0] + t * t * p1[0],
             (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * c[1] + t * t * p1[1]) for t in (i / n for i in range(n + 1))]

def vgrad(mask, top_y, bot_y, stops):
    """Fill the mask with a vertical gradient through the given (offset, rgb) stops."""
    g = Image.new('RGB', (SS, SS))
    gd = ImageDraw.Draw(g)
    for y in range(int(top_y), int(bot_y) + 1):
        t = (y - top_y) / max(1, bot_y - top_y)
        for (o0, c0), (o1, c1) in zip(stops, stops[1:]):
            if o0 <= t <= o1:
                f = (t - o0) / (o1 - o0)
                gd.line([(0, y), (SS, y)], fill=tuple(int(a + (b - a) * f) for a, b in zip(c0, c1)))
                break
    img.paste(g, (0, 0), mask)

BROWN = (165, 98, 11)
# shadow
sh = Image.new('L', (SS, SS), 0)
ImageDraw.Draw(sh).ellipse([*P(22, 116), *P(198, 136)], fill=150)
img = Image.composite(Image.new('RGB', (SS, SS), (4, 28, 36)), img, sh.filter(ImageFilter.GaussianBlur(28)))
# body
body = quad((12, 116), (14, 50), (110, 34))[:-1] + quad((110, 34), (206, 50), (208, 116))[:-1] + quad((208, 116), (110, 132), (12, 116))
body = [P(*p) for p in body]
m = Image.new('L', (SS, SS), 0); ImageDraw.Draw(m).polygon(body, fill=255)
vgrad(m, P(0, 34)[1], P(0, 132)[1], [(0, (255, 233, 138)), (.6, (242, 180, 44)), (1, (196, 122, 16))])
d = ImageDraw.Draw(img)
d.line(body + [body[0]], fill=BROWN, width=int(3 * K), joint='curve')
# crimp along the top
for i in range(23):
    t = i / 22
    x = (1 - t) ** 2 * 16 + 2 * (1 - t) * t * 110 + t * t * 204
    y = (1 - t) ** 2 * 112 + 2 * (1 - t) * t * -20 + t * t * 112 + 2
    ang = math.radians((t - .5) * 120)
    pts = [P(x + 7 * math.cos(a) * math.cos(ang) - 5.5 * math.sin(a) * math.sin(ang),
             y + 7 * math.cos(a) * math.sin(ang) + 5.5 * math.sin(a) * math.cos(ang)) for a in (j / 40 * math.tau for j in range(40))]
    cm = Image.new('L', (SS, SS), 0); ImageDraw.Draw(cm).polygon(pts, fill=255)
    ys = [p[1] for p in pts]
    vgrad(cm, min(ys), max(ys), [(0, (255, 241, 166)), (1, (224, 155, 30))])
    d = ImageDraw.Draw(img)
    d.line(pts + [pts[0]], fill=BROWN, width=int(1.4 * K), joint='curve')
# steam vents and shine
for cx, cy in ((60, 92), (100, 86), (140, 92)):
    d.line([P(*p) for p in quad((cx, cy), (cx + 8, cy - 6), (cx + 16, cy), 20)], fill=(196, 128, 40), width=int(3 * K), joint='curve')
shine = Image.new('L', (SS, SS), 0)
ImageDraw.Draw(shine).line([P(*p) for p in quad((40, 104), (60, 70), (100, 62), 30)], fill=125, width=int(6 * K), joint='curve')
img = Image.composite(Image.new('RGB', (SS, SS), (255, 255, 255)), img, shine)
d = ImageDraw.Draw(img)

# sparkles
def sparkle(x, y, r):
    pts = []
    for k in range(8):
        a = k * math.pi / 4 - math.pi / 2
        rr = r if k % 2 == 0 else r * .28
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    d.polygon(pts, fill=(255, 247, 200))
sparkle(SS * .2, SS * .25, 110); sparkle(SS * .8, SS * .3, 80); sparkle(SS * .83, SS * .75, 95); sparkle(SS * .17, SS * .72, 60)

img = img.resize((S, S), Image.LANCZOS)
out = os.path.join(os.path.dirname(__file__), '..', 'assets')
for n in (180, 192, 512):
    img.resize((n, n), Image.LANCZOS).save(os.path.join(out, f'icon-{n}.png'))
if os.environ.get('ICON_PREVIEW'):           # optional full-size copy for checking by eye
    img.save(os.environ['ICON_PREVIEW'])
print('ok')
