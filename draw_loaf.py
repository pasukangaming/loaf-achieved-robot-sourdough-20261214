"""Draw 'Loaf Achieved': a flour-dusted kitchen robot hoisting its first
lopsided sourdough. Rendered fresh with Pillow at 2x, downscaled to the
1024x1024 entry.png the competition gate asks for."""

import math
import random

from PIL import Image, ImageDraw, ImageFilter

S = 2  # supersample factor; everything below is in final-image units
W = H = 1024
rng = random.Random(20261214)

img = Image.new("RGB", (W * S, H * S), (253, 231, 199))
d = ImageDraw.Draw(img, "RGBA")


def sc(v):
    return v * S


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def ellipse(x0, y0, x1, y1, **kw):
    d.ellipse(box(x0, y0, x1, y1), **kw)


def rrect(x0, y0, x1, y1, r, **kw):
    d.rounded_rectangle(box(x0, y0, x1, y1), radius=sc(r), **kw)


def line(pts, fill, width):
    d.line([(sc(x), sc(y)) for x, y in pts], fill=fill, width=int(sc(width)),
           joint="curve")


def poly(pts, **kw):
    d.polygon([(sc(x), sc(y)) for x, y in pts], **kw)


def arc(x0, y0, x1, y1, a0, a1, fill, width):
    d.arc(box(x0, y0, x1, y1), a0, a1, fill=fill, width=int(sc(width)))


def blob(cx, cy, rx, ry, fill, wobble=0.09, seed=1, rot=0.0):
    """A soft organic blob: a wobbled ellipse, optionally rotated."""
    phase = (seed * 1.7) % 6.28
    pts = []
    for i in range(48):
        t = i / 48 * 2 * math.pi
        k = 1 + wobble * math.sin(3 * t + phase) \
            + wobble * 0.5 * math.sin(5 * t + seed)
        x, y = rx * k * math.cos(t), ry * k * math.sin(t)
        xr = x * math.cos(rot) - y * math.sin(rot)
        yr = x * math.sin(rot) + y * math.cos(rot)
        pts.append((cx + xr, cy + yr))
    poly(pts, fill=fill)
    return pts


def shadow(cx, cy, rx, ry, alpha=70):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.ellipse(box(cx - rx, cy - ry, cx + rx, cy + ry),
               fill=(120, 70, 40, alpha))
    img.paste(Image.alpha_composite(
        Image.new("RGBA", img.size, (0, 0, 0, 0)),
        layer.filter(ImageFilter.GaussianBlur(sc(14)))), (0, 0), layer)


# ---------------------------------------------------------------- kitchen
# warm wall gradient, peach at top melting into cream
for y in range(H):
    t = y / H
    col = (int(255 - 18 * t), int(224 - 34 * t), int(178 - 30 * t))
    d.rectangle(box(0, y, W, y + 1), fill=col)

# arched window, morning light, left
rrect(64, 92, 300, 470, 110, fill=(255, 246, 214))
rrect(64, 92, 300, 470, 110, outline=(196, 128, 84), width=int(sc(14)))
line([(182, 100), (182, 462)], (196, 128, 84), 10)
line([(72, 286), (292, 286)], (196, 128, 84), 10)
ellipse(104, 138, 168, 202, fill=(255, 205, 92))          # little sun
for cx, cy, r in [(226, 176, 30), (252, 190, 22), (118, 392, 26), (148, 404, 18)]:
    ellipse(cx - r, cy - r * 0.55, cx + r, cy + r * 0.55, fill=(255, 255, 255, 210))
# light shaft spilling in
poly([(300, 150), (640, 470), (560, 560), (250, 330)], fill=(255, 240, 190, 52))

# shelf with jam jars, right and low, so the loaf owns the top centre
rrect(756, 472, 976, 494, 8, fill=(176, 112, 70))
for jx, jc in [(800, (214, 92, 84)), (868, (240, 170, 74)), (934, (146, 178, 110))]:
    rrect(jx - 24, 402, jx + 24, 474, 12, fill=jc)
    rrect(jx - 26, 388, jx + 26, 410, 8, fill=(122, 78, 52))
    rrect(jx - 16, 420, jx - 7, 460, 5, fill=(255, 255, 255, 90))
# a little potted herb under the shelf
poly([(838, 560), (894, 560), (884, 618), (848, 618)], fill=(206, 116, 84))
for hx, hy in [(848, 536), (866, 520), (886, 538)]:
    blob(hx, hy, 24, 30, (116, 178, 120), seed=hx)

# bunting high across the top for a tiny celebration
line([(0, 10), (340, 44), (700, 34), (1024, 6)], (196, 128, 84), 4)
flag_cols = [(232, 116, 96), (248, 196, 92), (120, 190, 168), (244, 150, 170)]
for i in range(11):
    t = i / 10
    x = 26 + t * 960
    y = 12 + 26 * math.sin(t * math.pi) - 4 * t
    poly([(x, y), (x + 44, y + 3), (x + 22, y + 46)], fill=flag_cols[i % 4])

# wooden counter / floorboards
d.rectangle(box(0, 806, W, H), fill=(198, 132, 84))
for y in (852, 908, 964):
    line([(0, y), (W, y)], (170, 106, 64), 5)
for x in (140, 420, 700, 930):
    line([(x, 806), (x - 60, H)], (176, 112, 68), 4)
d.rectangle(box(0, 792, W, 820), fill=(222, 158, 104))
line([(0, 792), (W, 792)], (176, 112, 68), 5)

shadow(512, 946, 300, 44, 80)

# ------------------------------------------------------------- flour mess
# flour sack slumped bottom left, mouth open, still spilling
blob(206, 906, 158, 38, (255, 252, 246), seed=7)
blob(338, 926, 116, 28, (255, 250, 240), seed=8)
rrect(108, 756, 296, 902, 34, fill=(238, 220, 188))
rrect(108, 756, 296, 902, 34, outline=(206, 178, 140), width=int(sc(6)))
ellipse(124, 730, 282, 792, fill=(250, 240, 220))
ellipse(142, 738, 264, 784, fill=(255, 252, 246))
blob(202, 756, 52, 18, (255, 255, 255), seed=17)           # flour heaped in mouth
poly([(108, 800), (150, 782), (146, 902), (112, 902)], fill=(226, 202, 164))
# folded cuff + twine, so it reads as a sack, not a canister
rrect(104, 776, 300, 818, 16, fill=(244, 228, 196))
rrect(104, 776, 300, 818, 16, outline=(206, 178, 140), width=int(sc(5)))
line([(104, 824), (300, 824)], (196, 148, 96), 6)
poly([(262, 824), (292, 806), (296, 838)], fill=(196, 148, 96))
poly([(262, 824), (294, 846), (268, 858)], fill=(182, 134, 84))
# wheat sprig printed on the sack
line([(202, 886), (204, 822)], (204, 158, 82), 6)
for k in range(4):
    yy = 878 - k * 15
    line([(203, yy), (180, yy - 15)], (204, 158, 82), 6)
    line([(203, yy), (228, yy - 15)], (204, 158, 82), 6)
# rolling pin abandoned on the flour, right (drawn over the spill)
blob(838, 928, 132, 24, (255, 251, 242, 210), seed=9)
line([(742, 902), (924, 870)], (214, 164, 104), 48)
line([(742, 902), (924, 870)], (238, 198, 144), 34)
line([(756, 892), (910, 862)], (250, 224, 180), 12)
line([(706, 914), (750, 905)], (176, 120, 76), 17)
line([(916, 876), (964, 866)], (176, 120, 76), 17)
blob(830, 890, 60, 13, (255, 252, 246, 220), seed=19)

# ------------------------------------------------------------------ robot
# stubby legs + big shoes standing in the flour
for lx in (452, 572):
    rrect(lx - 26, 806, lx + 26, 884, 20, fill=(84, 128, 140))
    ellipse(lx - 58, 866, lx + 62, 922, fill=(70, 104, 118))
    ellipse(lx - 58, 866, lx + 62, 900, fill=(92, 138, 150))
    blob(lx, 884, 56, 20, (255, 252, 246, 235), seed=lx)   # flour on shoes

# round teal body
ellipse(356, 540, 668, 856, fill=(94, 172, 178))
ellipse(356, 540, 668, 856, outline=(58, 118, 128), width=int(sc(7)))
ellipse(392, 566, 500, 700, fill=(255, 255, 255, 52))      # sheen
# belly panel + heart light
ellipse(446, 716, 578, 826, fill=(250, 240, 216))
ellipse(446, 716, 578, 826, outline=(58, 118, 128), width=int(sc(5)))
blob(512, 762, 20, 18, (240, 110, 110), seed=3)
poly([(496, 756), (528, 756), (512, 792)], fill=(240, 110, 110))

# apron, dusted white, tied in a bow at the side
poly([(404, 616), (620, 616), (652, 812), (372, 812)], fill=(255, 250, 238))
poly([(404, 616), (620, 616), (632, 700), (392, 700)], fill=(255, 255, 255, 120))
line([(404, 616), (372, 812)], (226, 204, 176), 6)
line([(620, 616), (652, 812)], (226, 204, 176), 6)
# apron pocket, empty: both hands are busy, after all
rrect(452, 730, 572, 792, 14, fill=(255, 252, 244))
rrect(452, 730, 572, 792, 14, outline=(226, 204, 176), width=int(sc(6)))
# bow tied at the left hip, clear of the raised arm
poly([(392, 700), (330, 664), (326, 728)], fill=(240, 140, 150))
poly([(392, 700), (338, 744), (372, 770)], fill=(232, 124, 140))
ellipse(378, 684, 410, 716, fill=(214, 100, 118))
# flour dust all over the apron: smears + handprint-ish blobs
for cx, cy, r, sd in [(452, 660, 44, 11), (566, 690, 36, 12), (500, 788, 40, 13),
                      (424, 762, 28, 14), (606, 776, 26, 15)]:
    blob(cx, cy, r, r * 0.62, (255, 255, 255, 215), seed=sd)

# (arms are drawn after the head, below, so they read in front of the body)

# head: big, round, cream, with ear dials
for ex in (330, 694):
    ellipse(ex - 34, 446, ex + 34, 530, fill=(240, 170, 84))
    ellipse(ex - 17, 464, ex + 17, 512, fill=(214, 138, 64))
ellipse(330, 330, 694, 640, fill=(255, 244, 222))
ellipse(330, 330, 694, 640, outline=(198, 150, 104), width=int(sc(7)))
ellipse(366, 356, 486, 462, fill=(255, 255, 255, 90))
# face screen
rrect(378, 398, 646, 584, 84, fill=(52, 72, 84))
rrect(378, 398, 646, 584, 84, outline=(38, 56, 66), width=int(sc(6)))
# left eye: huge glowing, starry with pride
ellipse(424, 446, 492, 526, fill=(255, 224, 130))
ellipse(424, 446, 492, 526, outline=(255, 196, 84), width=int(sc(5)))
ellipse(446, 472, 472, 504, fill=(74, 58, 40))
ellipse(450, 458, 468, 478, fill=(255, 255, 255))
# right eye: squinting shut with effort/pride (happy arc)
arc(536, 452, 612, 528, 200, 340, (255, 224, 130), 15)
# raised brows
arc(420, 420, 496, 470, 205, 330, (255, 214, 150), 10)
arc(540, 424, 608, 468, 215, 330, (255, 214, 150), 10)
# proud wobbly grin + a tiny tooth
arc(452, 492, 576, 580, 18, 162, (255, 236, 190), 14)
poly([(498, 540), (526, 540), (512, 566)], fill=(255, 255, 255))
# rosy cheeks, one flour-smeared
ellipse(392, 516, 452, 556, fill=(248, 150, 140, 190))
ellipse(576, 516, 636, 556, fill=(248, 150, 140, 190))
blob(606, 534, 34, 18, (255, 255, 255, 200), seed=21)
# flour dusting across the whole face + a handprint on the forehead
blob(430, 382, 70, 26, (255, 255, 255, 220), seed=22)
blob(596, 372, 54, 22, (255, 255, 255, 200), seed=23)
blob(512, 352, 40, 18, (255, 255, 255, 230), seed=24)
for fx, fy in [(398, 470), (640, 452), (452, 600), (580, 604)]:
    blob(fx, fy, 22, 13, (255, 255, 255, 170), seed=fx)

# tilted chef hat, also losing the flour fight
hat = Image.new("RGBA", img.size, (0, 0, 0, 0))
hd = ImageDraw.Draw(hat)
for hx, hy, hr in [(430, 300, 74), (512, 268, 88), (594, 300, 74)]:
    hd.ellipse(box(hx - hr, hy - hr * 0.78, hx + hr, hy + hr * 0.78),
               fill=(255, 252, 246, 255))
hd.rounded_rectangle(box(404, 300, 620, 368), radius=sc(26),
                     fill=(255, 248, 236, 255))
hd.rounded_rectangle(box(404, 300, 620, 368), radius=sc(26),
                     outline=(226, 204, 176, 255), width=int(sc(6)))
hat = hat.rotate(7, center=(sc(512), sc(330)), resample=Image.BICUBIC)
img.paste(hat, (0, 0), hat)
blob(470, 268, 46, 20, (255, 255, 255, 235), seed=31)
# antenna poking out beside the hat, wheat-tipped
line([(656, 372), (706, 282)], (120, 140, 148), 9)
ellipse(688, 246, 724, 288, fill=(248, 196, 92))
ellipse(696, 254, 716, 280, fill=(255, 224, 140))

# segmented arms stretched overhead, elbows out, hoisting the board
for shoulder, elbow, hand in [((378, 648), (258, 508), (290, 296)),
                              ((646, 648), (766, 520), (734, 330))]:
    line([shoulder, elbow], (70, 128, 140), 54)
    line([elbow, hand], (70, 128, 140), 48)
    line([shoulder, elbow], (104, 178, 184), 36)
    line([elbow, hand], (104, 178, 184), 32)
    for jx, jy, jr in [(shoulder[0], shoulder[1], 36), (elbow[0], elbow[1], 30)]:
        ellipse(jx - jr, jy - jr, jx + jr, jy + jr, fill=(70, 128, 140))
        ellipse(jx - 12, jy - 12, jx + 12, jy + 12, fill=(250, 214, 120))
    blob(elbow[0], elbow[1] - 12, 24, 12, (255, 252, 246, 200), seed=elbow[0])

# ------------------------------------------------------- the mighty loaf
# wooden board held overhead, tilting with the weight
board = Image.new("RGBA", img.size, (0, 0, 0, 0))
bd = ImageDraw.Draw(board)
bd.rounded_rectangle(box(196, 262, 828, 308), radius=sc(22),
                     fill=(206, 150, 96, 255))
bd.rounded_rectangle(box(196, 262, 828, 288), radius=sc(12),
                     fill=(226, 176, 120, 255))
for gx in (300, 470, 640):
    bd.line([(sc(gx), sc(272)), (sc(gx + 60), sc(300))],
            fill=(182, 124, 74, 255), width=int(sc(5)))
board = board.rotate(-4, center=(sc(512), sc(260)), resample=Image.BICUBIC)
img.paste(board, (0, 0), board)

# loaf layer: hilariously lopsided, sagging off the right end of the board.
# One silhouette: a dome whose right side droops well past the board edge.
loaf = Image.new("RGBA", img.size, (0, 0, 0, 0))
ld = ImageDraw.Draw(loaf)
silhouette = []
for i in range(72):
    t = i / 72 * 2 * math.pi
    # stretch the lower-right quadrant downward: the sag
    sag = max(0.0, math.cos(t - 0.7)) ** 2 * 62
    x = 512 + 252 * math.cos(t) + 26 * math.sin(t)
    y = 196 + 104 * math.sin(t) + sag * (1 if math.sin(t) > 0 else 0.25)
    silhouette.append((sc(x), sc(y)))
ld.polygon(silhouette, fill=(218, 152, 78, 255))
ld.line(silhouette + [silhouette[0]], fill=(168, 102, 46, 255),
        width=int(sc(7)), joint="curve")
# crust shading: a soft highlight dome and toasted patches low on the crust
ld.ellipse(box(308, 112, 586, 224), fill=(240, 188, 110, 190))
for px, py, pr in [(368, 238, 52), (540, 252, 44), (676, 262, 40)]:
    ld.ellipse(box(px - pr, py - pr * 0.55, px + pr, py + pr * 0.55),
               fill=(194, 120, 54, 70))
# flour dusting on top: broken, translucent smears, not fried eggs
for px, py, pr, sd in [(424, 142, 78, 41), (562, 132, 58, 42), (338, 170, 42, 43)]:
    pts = []
    for i in range(40):
        t = i / 40 * 2 * math.pi
        k = 1 + 0.14 * math.sin(3 * t + sd)
        pts.append((sc(px + pr * k * math.cos(t)),
                    sc(py + pr * 0.36 * k * math.sin(t))))
    ld.polygon(pts, fill=(255, 248, 232, 125))
# scoring: three curved slashes opening pale, each with a toasted lip
for sx, sy in [(348, 196), (468, 178), (588, 192)]:
    slash = [(sc(sx + k * 11), sc(sy - k * 5 + 10 * math.sin(k / 7 * math.pi)))
             for k in range(8)]
    ld.line(slash, fill=(172, 106, 50, 255), width=int(sc(21)), joint="curve")
    ld.line([(x, y - sc(4)) for x, y in slash], fill=(255, 241, 212, 255),
            width=int(sc(14)), joint="curve")
loaf = loaf.rotate(-4, center=(sc(512), sc(260)), resample=Image.BICUBIC)
img.paste(loaf, (0, 0), loaf)

# hands gripping the board from below, floury mittens
for hx, hy in [(288, 292), (736, 328)]:
    ellipse(hx - 40, hy - 34, hx + 40, hy + 38, fill=(255, 244, 222))
    ellipse(hx - 40, hy - 34, hx + 40, hy + 38,
            outline=(198, 150, 104), width=int(sc(6)))
    for fx in (-22, 0, 22):
        arc(hx + fx - 13, hy - 30, hx + fx + 13, hy + 6, 180, 360,
            (198, 150, 104), 5)
    blob(hx, hy + 8, 30, 16, (255, 255, 255, 220), seed=hx)

# steam curls + crumbs + flour puffs in the air
for sx, sy in [(392, 88), (512, 74), (632, 92)]:
    pts = [(sx + 14 * math.sin(t / 18), sy - t) for t in range(0, 44, 6)]
    line(pts, (255, 255, 255, 210), 9)
for _ in range(26):
    cx, cy = rng.uniform(240, 800), rng.uniform(300, 760)
    r = rng.uniform(3, 9)
    ellipse(cx - r, cy - r, cx + r, cy + r, fill=(255, 252, 246, 190))
# crumbs raining off the sagging edge
for cx, cy, cr in [(806, 372, 12), (838, 424, 10), (792, 452, 9), (852, 486, 8)]:
    blob(cx, cy, cr, cr * 0.8, (216, 156, 88), seed=cx)
# tremble lines: the board is heavier than the robot admits
for tx, ty, ta in [(828, 286, 1), (842, 342, 1)]:
    arc(tx - 26, ty - 26, tx + 26, ty + 26,
        110 if ta < 0 else -70, 250 if ta < 0 else 70, (176, 120, 76, 200), 7)
for cx, cy, r in [(238, 560, 34), (796, 580, 38), (262, 700, 26), (772, 712, 28)]:
    blob(cx, cy, r, r * 0.7, (255, 252, 246, 150), seed=cx)

# sparkles of triumph around the loaf
for sx, sy, sr in [(210, 150, 26), (856, 128, 30), (884, 300, 20), (168, 330, 18)]:
    poly([(sx, sy - sr), (sx + sr * 0.28, sy - sr * 0.28), (sx + sr, sy),
          (sx + sr * 0.28, sy + sr * 0.28), (sx, sy + sr),
          (sx - sr * 0.28, sy + sr * 0.28), (sx - sr, sy),
          (sx - sr * 0.28, sy - sr * 0.28)], fill=(255, 206, 92))

# soft vignette to keep eyes centre-frame
vig = Image.new("L", img.size, 0)
vd = ImageDraw.Draw(vig)
vd.ellipse(box(-160, -160, W + 160, H + 160), fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(sc(90)))
img = Image.composite(img, Image.new("RGB", img.size, (226, 168, 118)), vig)

img = img.resize((W, H), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("wrote entry.png", img.size)
