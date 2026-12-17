#!/usr/bin/env python3
"""Render 'Deny Everything: The Cat on the Keyboard' (1024x1024).

One-glance gag: a huge orange cat sits ON the keyboard, one paw still
planted on the giant red ENTER key, the other paw raised palm-out in
denial, crooked halo, eyes sliding sideways. Behind it the glowing
screen shows the gibberish it typed -- and a red EMAIL SENT TO BOSS!
stamp, which is why it is denying everything.
Drawn at 2x with PIL, downscaled for clean edges. Local render only;
the shipped entrypoint (main.py) is stdlib-only and copies entry.png.
"""
import math
from PIL import Image, ImageDraw, ImageFont

S = 2  # supersample
W = H = 1024 * S
OUT = "entry.png"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

INK = (43, 30, 24)
WALL = (23, 58, 66)
WALL2 = (16, 42, 50)
SCREEN = (178, 242, 214)
SCREEN_D = (24, 92, 74)
ORANGE = (245, 146, 44)
ORANGE_D = (214, 108, 24)
CREAM = (255, 238, 210)
PINK = (244, 150, 160)
RED = (220, 48, 48)
YELLOW = (255, 205, 60)
WHITE = (255, 255, 255)


def sc(v):
    return int(v * S)


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def font(path, size):
    return ImageFont.truetype(path, sc(size))


def ellipse(d, xy, fill, outline=INK, width=7):
    d.ellipse(box(*xy), fill=fill, outline=outline, width=sc(width))


def rrect(d, xy, r, fill, outline=INK, width=7):
    d.rounded_rectangle(box(*xy), radius=sc(r), fill=fill,
                        outline=outline, width=sc(width))


def line(d, pts, fill=INK, width=7):
    d.line([(sc(x), sc(y)) for x, y in pts], fill=fill, width=sc(width),
           joint="curve")


def text(d, xy, s, fnt, fill, anchor="mm"):
    d.text((sc(xy[0]), sc(xy[1])), s, font=fnt, fill=fill, anchor=anchor)


def poly(d, pts, fill, outline=INK, width=7):
    p = [(sc(x), sc(y)) for x, y in pts]
    d.polygon(p, fill=fill)
    d.line(p + [p[0]], fill=outline, width=sc(width), joint="curve")


def main():
    img = Image.new("RGB", (W, H), WALL)
    d = ImageDraw.Draw(img, "RGBA")
    # wall vignette bands + spotlight
    for i in range(24):
        a = int(70 * (1 - i / 24))
        d.ellipse(box(512 - 620 + i * 14, -420 + i * 10,
                      512 + 620 - i * 14, 760 - i * 8),
                  fill=(255, 230, 170, a // 6))
    d.rectangle(box(0, 900, 1024, 1024), fill=WALL2)

    # ---- monitor with glowing gibberish ----
    rrect(d, (58, 42, 966, 500), 34, (28, 32, 40), width=8)
    rrect(d, (88, 72, 936, 470), 22, SCREEN, outline=(10, 20, 18), width=5)
    # email window header
    d.rounded_rectangle(box(88, 72, 936, 138), radius=sc(22),
                        fill=(240, 248, 244))
    d.rectangle(box(88, 116, 936, 138), fill=(240, 248, 244))
    ellipse(d, (116, 92, 140, 116), RED, width=3)
    ellipse(d, (152, 92, 176, 116), YELLOW, width=3)
    ellipse(d, (188, 92, 212, 116), (70, 190, 110), width=3)
    text(d, (560, 105), "To: BOSS   Subject: asdfghjkl", font(MONO, 34),
         (40, 60, 55))
    gib = ["asdfghjkl;;;;  qqqqwwww",
           "pawpawpaw!!!!  zxcvbnm;",
           "mmmmmmmm 1111  ;;;;;;;;"]
    for i, g in enumerate(gib):
        text(d, (512, 178 + i * 58), g, font(MONO, 46), SCREEN_D)

    # ---- cat body (sitting, huge, centre) ----
    ellipse(d, (252, 560, 772, 960), ORANGE, width=9)          # body
    ellipse(d, (372, 660, 652, 950), CREAM, width=0)           # belly
    # tail curling up right side, tip twitching
    line(d, [(730, 880), (850, 840), (890, 720), (855, 610)],
         fill=ORANGE_D, width=52)
    line(d, [(730, 880), (850, 840), (890, 720), (855, 610)],
         fill=ORANGE, width=38)
    ellipse(d, (818, 565, 892, 640), ORANGE, width=6)
    line(d, [(832, 590), (878, 590)], fill=ORANGE_D, width=12)
    # body stripes
    for x, y in [(300, 700), (292, 770), (700, 700), (712, 770)]:
        line(d, [(x, y), (x + (46 if x < 512 else -46), y + 16)],
             fill=ORANGE_D, width=14)

    # ---- ears ----
    poly(d, [(300, 330), (268, 150), (440, 238)], ORANGE, width=9)
    poly(d, [(724, 330), (756, 150), (584, 238)], ORANGE, width=9)
    poly(d, [(318, 300), (300, 198), (402, 252)], PINK, width=4)
    poly(d, [(706, 300), (724, 198), (622, 252)], PINK, width=4)

    # ---- head ----
    ellipse(d, (252, 205, 772, 665), ORANGE, width=10)
    # forehead stripes
    for x in (440, 512, 584):
        line(d, [(x, 232), (x, 292)], fill=ORANGE_D, width=16)
    # muzzle
    ellipse(d, (392, 470, 632, 625), CREAM, width=0)
    # cheeks blush
    ellipse(d, (300, 480, 392, 540), (250, 170, 130, 160), width=0)
    ellipse(d, (632, 480, 724, 540), (250, 170, 130, 160), width=0)

    # innocent denying eyes: huge, pupils slid sideways (away from stamp)
    for cx in (408, 616):
        ellipse(d, (cx - 74, 330, cx + 74, 486), WHITE, width=8)
        ellipse(d, (cx - 58, 372, cx - 2, 452), INK, width=0)  # pupil left
        ellipse(d, (cx - 48, 384, cx - 26, 408), WHITE, width=0)
    # raised worried brows
    line(d, [(338, 322), (470, 292)], width=13)
    line(d, [(554, 292), (686, 322)], width=13)
    # nose + tiny flat denial mouth
    poly(d, [(488, 502), (536, 502), (512, 530)], (232, 96, 110), width=5)
    line(d, [(512, 530), (512, 552)], width=7)
    line(d, [(468, 568), (556, 568)], width=10)   # flat "nope" mouth
    # whiskers, drooping guilty
    for y0, y1 in [(510, 540), (545, 585)]:
        line(d, [(380, y0), (238, y1)], width=6)
        line(d, [(644, y0), (786, y1)], width=6)
    # sweat drops flying
    for x, y, r in [(238, 300, 26), (792, 252, 30)]:
        poly(d, [(x, y - r * 1.7), (x - r * 0.75, y + r * 0.6),
                 (x + r * 0.75, y + r * 0.6)], (120, 205, 255), width=5)
        ellipse(d, (x - r * 0.75, y - r * 0.2, x + r * 0.75, y + r),
                (120, 205, 255), width=5)
    # crooked halo (the denial crown)
    halo = Image.new("RGBA", (sc(360), sc(130)), (0, 0, 0, 0))
    hd = ImageDraw.Draw(halo)
    hd.ellipse([sc(14), sc(30), sc(346), sc(104)], outline=YELLOW + (255,),
               width=sc(22))
    hd.ellipse([sc(14), sc(30), sc(346), sc(104)], outline=INK + (255,),
               width=sc(4))
    halo = halo.rotate(-16, expand=True, resample=Image.BICUBIC)
    img.paste(halo, (sc(330), sc(52)), halo)
    d = ImageDraw.Draw(img, "RGBA")

    # red SENT stamp, tilted, fully inside screen right of the head
    stamp = Image.new("RGBA", (sc(300), sc(104)), (0, 0, 0, 0))
    sd = ImageDraw.Draw(stamp)
    sd.rounded_rectangle([sc(6), sc(6), sc(294), sc(98)], radius=sc(16),
                         outline=RED + (255,), width=sc(9))
    sd.text((sc(150), sc(52)), "SENT!", font=font(BOLD, 62),
            fill=RED + (255,), anchor="mm")
    stamp = stamp.rotate(9, expand=True, resample=Image.BICUBIC)
    img.paste(stamp, (sc(688), sc(330)), stamp)
    d = ImageDraw.Draw(img, "RGBA")

    # ---- keyboard foreground (cat sits ON it) ----
    poly(d, [(38, 838), (986, 838), (1024, 1024), (0, 1024)],
         (38, 42, 54), width=8)
    # key rows in perspective
    rows = [(856, 30, 17), (900, 36, 15), (950, 44, 13)]
    for ri, (y, kh, n) in enumerate(rows):
        kw = 880 / n
        for i in range(n):
            x = 72 + i * kw
            if ri == 2 and i >= n - 4:
                continue  # space for ENTER
            shade = (225, 230, 238) if (i + ri) % 5 else (170, 215, 205)
            rrect(d, (x + 3, y, x + kw - 6, y + kh), 7, shade, width=4)
    # giant red ENTER key, bottom right (label peeks below the paw)
    rrect(d, (730, 932, 984, 1016), 12, RED, width=7)
    text(d, (857, 994), "ENTER ↵", font(BOLD, 38), WHITE)
    # hind foot planted ON the keys: the cat is sitting on the keyboard
    ellipse(d, (268, 818, 486, 902), ORANGE, width=9)
    for cx in (330, 392, 452):
        line(d, [(cx, 832), (cx, 866)], fill=ORANGE_D, width=10)
    ellipse(d, (520, 826, 700, 896), ORANGE, width=9)
    for cx in (572, 624, 672):
        line(d, [(cx, 838), (cx, 868)], fill=ORANGE_D, width=10)
    # paw prints / pressed keys glow under body
    ellipse(d, (150, 856, 250, 890), (255, 220, 120, 120), width=0)

    # ---- raised denial paw (left, palm out) ----
    line(d, [(330, 700), (196, 560)], fill=ORANGE_D, width=74)
    line(d, [(330, 700), (196, 560)], fill=ORANGE, width=58)
    ellipse(d, (112, 430, 282, 600), ORANGE, width=9)          # paw
    ellipse(d, (152, 492, 242, 572), PINK, width=5)            # main pad
    for cx, cy in [(140, 462), (197, 444), (254, 462)]:
        ellipse(d, (cx - 24, cy - 24, cx + 24, cy + 24), PINK, width=5)
    # ---- guilty paw planted ON the ENTER key (right) ----
    line(d, [(680, 720), (838, 905)], fill=ORANGE_D, width=80)
    line(d, [(680, 720), (838, 905)], fill=ORANGE, width=64)
    ellipse(d, (748, 848, 958, 966), ORANGE, width=9)          # paw on ENTER
    for cx in (800, 862, 922):                                  # toe beans
        line(d, [(cx, 862), (cx, 900)], fill=ORANGE_D, width=10)
    # impact starburst where paw hits ENTER
    for ang in range(0, 360, 45):
        x1 = 853 + 118 * math.cos(math.radians(ang))
        y1 = 907 + 62 * math.sin(math.radians(ang))
        x2 = 853 + 152 * math.cos(math.radians(ang))
        y2 = 907 + 84 * math.sin(math.radians(ang))
        if y2 < 1018:
            line(d, [(x1, y1), (x2, y2)], fill=YELLOW, width=11)

    # ---- speech bubble: the denial ----
    rrect(d, (26, 118, 330, 232), 40, WHITE, width=8)
    poly(d, [(250, 224), (330, 300), (180, 232)], WHITE, width=6)
    d.rectangle(box(190, 206, 300, 240), fill=WHITE)
    text(d, (178, 158), "WASN'T", font(BOLD, 52), INK)
    text(d, (178, 208), "ME!", font(BOLD, 52), RED)

    img = img.resize((1024, 1024), Image.LANCZOS)
    img.save(OUT, optimize=True)
    print(OUT, img.size)


if __name__ == "__main__":
    main()
