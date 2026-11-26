#!/usr/bin/env python3
"""Draw the 26 November 2026 news collage deterministically to entry.png (1024x1024)."""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (13, 16, 26)
PANEL = (24, 30, 46)
PANEL2 = (26, 36, 38)
IVORY = (243, 238, 224)
GREY = (178, 176, 164)
DIM = (130, 128, 118)
GREEN = (88, 224, 148)    # rally only
RED = (232, 84, 74)       # storm / war tiles only
AMBER = (245, 179, 66)
BLUE = (96, 160, 245)

FD = "/usr/share/fonts/truetype/dejavu/"
FE = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"

def font(sz, bold=True):
    return ImageFont.truetype(FD + ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"), sz)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

def text_w(t, f):
    return d.textlength(t, font=f)

def wrap(t, f, maxw):
    words, lines, cur = t.split(), [], ""
    for w_ in words:
        cand = (cur + " " + w_).strip()
        if text_w(cand, f) <= maxw:
            cur = cand
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def draw_lines(x, y, lines, f, color, lh=None):
    lh = lh or int(f.size * 1.22)
    for ln in lines:
        d.text((x, y), ln, font=f, fill=color)
        y += lh
    return y

def fit_head(t, maxw, maxh, start=38, floor=20, bold=True, lh_r=1.16):
    sz = start
    while sz >= floor:
        f = font(sz, bold)
        lines = wrap(t, f, maxw)
        lh = int(sz * lh_r)
        if len(lines) * lh <= maxh:
            return f, lines, lh
        sz -= 2
    f = font(floor, bold)
    return f, wrap(t, f, maxw), int(floor * lh_r)

def fit_body(t, maxw, maxh, start=22, floor=16, lh_r=1.30):
    sz = start
    while sz >= floor:
        f = font(sz, False)
        lines = wrap(t, f, maxw)
        lh = int(sz * lh_r)
        if len(lines) * lh <= maxh:
            return f, lines, lh
        sz -= 1
    f = font(floor, False)
    return f, wrap(t, f, maxw), int(floor * lh_r)

def emoji_at(x, y, ch, size):
    f = ImageFont.truetype(FE, 109)  # bitmap strike: fixed size only
    tmp = Image.new("RGBA", (140, 140), (0, 0, 0, 0))
    td = ImageDraw.Draw(tmp)
    td.text((0, 0), ch, font=f, embedded_color=True)
    bb = tmp.getbbox()
    if bb:
        tmp = tmp.crop(bb)
    s = size / 109.0
    tmp = tmp.resize((max(1, int(tmp.width * s)), max(1, int(tmp.height * s))), Image.LANCZOS)
    img.paste(tmp, (int(x), int(y)), tmp)

def panel(x0, y0, x1, y1, fill=PANEL, r=18):
    d.rounded_rectangle([x0, y0, x1, y1], radius=r, fill=fill)

def kicker(x, y, t, color, bg):
    f = font(22)
    w_ = text_w(t, f) + 26
    d.rounded_rectangle([x, y, x + w_, y + 32], radius=9, fill=bg)
    d.text((x + 13, y + 2), t, font=f, fill=color)
    return w_

# background grid
for gx in range(0, W, 64):
    d.line([(gx, 0), (gx, H)], fill=(19, 24, 38))
for gy in range(0, H, 64):
    d.line([(0, gy), (W, gy)], fill=(19, 24, 38))

# ============ masthead ============
d.rectangle([0, 0, W, 118], fill=(10, 12, 22))
d.line([(0, 118), (W, 118)], fill=AMBER, width=4)
f_k = font(22)
kt = "THE WORLD IN ONE PAGE  ·  ALL OF THURSDAY'S NEWS"
d.text(((W - text_w(kt, f_k)) / 2, 12), kt, font=f_k, fill=GREY)
f_m = font(48)
mt = "THURSDAY 26 NOVEMBER 2026"
d.text(((W - text_w(mt, f_m)) / 2, 44), mt, font=f_m, fill=IVORY)

# ============ HERO: ASIA RALLY (134-382) ============
hx0, hy0, hx1, hy1 = 24, 134, W - 24, 382
panel(hx0, hy0, hx1, hy1, PANEL2, 22)
d.rounded_rectangle([hx0, hy0, hx1, hy1], radius=22, outline=GREEN, width=3)
kicker(hx0 + 26, hy0 + 16, "TOP STORY · MARKETS", GREEN, (18, 46, 32))
f_h1 = font(48)
d.text((hx0 + 26, hy0 + 58), "ASIA STOCKS SURGE", font=f_h1, fill=GREEN)
f_h2 = font(26)
d.text((hx0 + 26, hy0 + 116), "TAIPEI +9%  ·  KOSPI +6.3%  ·  TSMC +10%", font=f_h2, fill=IVORY)
f_h3, h3l, h3lh = fit_body("Investors shrug off the US tariff plan as less damaging than feared; Jensen Huang's return reinvigorates the AI trade after Nvidia's -8% slide.", 620, 70, start=21)
yy = hy0 + 152
for ln in h3l:
    d.text((hx0 + 26, yy), ln, font=f_h3, fill=GREY)
    yy += h3lh
# mini chart (right): uptrend
cx0, cy1 = 792, hy0 + 156
pts = [(0, 30), (20, 42), (40, 34), (60, 62), (80, 58), (100, 84), (120, 78), (140, 100), (160, 96), (178, 114)]
poly = [(cx0 + px, cy1 - py) for px, py in pts]
d.line(poly, fill=GREEN, width=5, joint="curve")
d.ellipse([poly[-1][0] - 7, poly[-1][1] - 7, poly[-1][0] + 7, poly[-1][1] + 7], fill=GREEN)
d.text((cx0 - 30, cy1 + 10), "TECH REBOUND", font=font(18, False), fill=DIM)
d.text((cx0 - 30, cy1 + 34), "TAIPEI +9%", font=font(22), fill=GREEN)

# ============ mid row: TARIFF FALLOUT + HORMUZ (398-618) ============
mw0, mw1 = 24, 556
mc0, mc1 = 568, W - 24
my0, my1 = 398, 618
panel(mw0, my0, mw1, my1, PANEL)
d.rounded_rectangle([mw0, my0, mw1, my1], radius=18, outline=AMBER, width=2)
kicker(mw0 + 22, my0 + 14, "TARIFF FALLOUT", AMBER, (52, 38, 14))
emoji_at(mw1 - 96, my0 + 12, "🧾", 56)
f_w, wl, wlh = fit_head("CHINA: 'BASELESS, POLITICAL MANIPULATION'", 400, 40, start=28, floor=22)
draw_lines(mw0 + 22, my0 + 56, wl, f_w, IVORY, wlh)
f_wc, wcl, wclh = fit_body("Trump's Section 301 tariffs hit 14 partners. Brazil's Lula: 'unacceptable' — retaliation warned; US keeps Korea's 15% rate.", 478, 56, start=19)
draw_lines(mw0 + 22, my0 + 124, wcl, f_wc, GREY, wclh)
d.text((mw0 + 22, my0 + 184), "Duties take effect next year — consultations first", font=font(20, False), fill=DIM)

panel(mc0, my0, mc1, my1, PANEL)
d.rounded_rectangle([mc0, my0, mc1, my1], radius=18, outline=RED, width=2)
kicker(mc0 + 22, my0 + 14, "HORMUZ", RED, (48, 20, 20))
emoji_at(mc1 - 84, my0 + 12, "🛢️", 50)
f_c, cl, clh = fit_head("TANKERS HIT NEAR KHASAB", 380, 40, start=30, floor=22)
draw_lines(mc0 + 22, my0 + 56, cl, f_c, IVORY, clh)
f_cc, ccl, cclh = fit_body("3 tankers struck in quick succession; IRGC claims naval mines. Oil traffic down 40%, prices edge up.", 380, 66, start=20)
draw_lines(mc0 + 22, my0 + 108, ccl, f_cc, GREY, cclh)
d.text((mc0 + 22, my0 + 188), "UKMTO: projectile hit ~11nm north of Oman", font=font(18, False), fill=DIM)

# ============ three lower tiles (634-856) ============
ly0, ly1 = 634, 856
tw = (W - 48 - 2 * 16) // 3
tiles = [
    ("STORM", "🌀", RED, "WORST EAST COAST STORM IN DECADES",
     "Thanksgiving storm floods the coast SC to Northeast; damaging winds, heavy rain. Macy's 100th parade POSTPONED to Saturday — first time ever. Hundreds of flights canceled.", 30),
    ("PYONGYANG", "☢️", AMBER, "KIM TOURS NUCLEAR PLANT",
     "Inspects nuclear materials facility, unveils new warheads; tactical nukes across domains. South Korea a 'harmful enemy state'.", 30),
    ("UKRAINE", "🎭", RED, "DOZENS OF NATIONS: STOP TEAR GAS",
     "OPCW confirms riot-control agent in Kyiv trench. Kyiv hits refineries; drone hits Russian warship in Libya.", 26),
]
for i, (tag, ic, col, head, sub, hmax) in enumerate(tiles):
    x0 = 24 + i * (tw + 16)
    x1 = x0 + tw
    panel(x0, ly0, x1, ly1, PANEL)
    d.rounded_rectangle([x0, ly0, x1, ly1], radius=18, outline=(52, 60, 84) if col is AMBER else (66, 34, 32), width=2)
    kicker(x0 + 18, ly0 + 14, tag, col, (30, 34, 50))
    f_t, tl, tlh = fit_head(head, tw - 36, hmax, start=26, floor=20)
    yy = draw_lines(x0 + 18, ly0 + 56, tl, f_t, IVORY, tlh)
    f_s, sl, slh = fit_body(sub, tw - 40, ly1 - (yy + 10) - 18, start=19, floor=14)
    draw_lines(x0 + 18, yy + 10, sl, f_s, GREY, slh)

# ============ footer ============
d.rectangle([0, 872, W, H], fill=(10, 12, 22))
d.line([(0, 872), (W, 872)], fill=(60, 70, 96), width=2)
f_ft = font(20, False)
rows = [
    ("ALSO TODAY:", AMBER, " US markets shut for Thanksgiving  ·  Kioxia, SoftBank surge  ·", GREY),
    (None, None, " Duties effective next year  ·  IAEA: Yongbyon enrichment extension completed", GREY),
]
xx = 20
label, lcol, seg, scol = rows[0]
d.text((xx, 884), label, font=f_ft, fill=lcol)
xx += text_w(label, f_ft)
d.text((xx, 884), seg, font=f_ft, fill=scol)
d.text((20, 914), rows[1][2], font=f_ft, fill=GREY)
foot_l = "SIX STORIES THAT MOVED THE WORLD — 26.11.2026"
foot_r = "MAKE.FUN · DAILY FRONT PAGE"
d.text((20, 952), foot_l, font=font(17), fill=DIM)
d.text((W - text_w(foot_r, font(17)) - 24, 952), foot_r, font=font(17), fill=DIM)
d.text((20, 984), "Wednesday's AI correction: Nasdaq -3%, Nvidia -8% — now stabilizing", font=font(17, False), fill=GREY)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, "PNG", optimize=True)
print(out, os.path.getsize(out), img.size)
