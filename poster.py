#!/usr/bin/env python3
"""The World Today: Friday 4 December 2026 - front page poster (refresh v3).

Draws a 1024x1024 newspaper front page with PIL and saves entry.png next to
this script. Run from the repo directory: python3 poster.py

Refresh v3 (5 Dec 2026): applies the scout correction list for 4 Dec -
Papua total 64, careful F-16 Hormuz wording, Bitcoin 4 Dec low and close,
Kyiv Friday-night toll 2 dead 12 wounded (5 Dec wave NOT mixed in), Ningde
tunnel 26 dead, Sarov and Beirut dated 3 Dec night / announced 4 Dec, and
final Wall Street closes. Depth pass: 19 readable verified stories, 10 drawn
scenes (maps, price chart, tunnel, skyline), key numbers with attribution.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

S = 2
W = H = 1024 * S

PAPER = (247, 243, 234)
INK = (20, 19, 16)
RED = (176, 34, 27)
NAVY = (19, 43, 74)
NAVY2 = (26, 60, 99)
GOLD = (255, 176, 32)
GOLD_D = (160, 110, 0)
GREY = (92, 85, 70)
CARD = (255, 253, 248)
LINE = (205, 198, 182)
CREAM = (247, 243, 234)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
BLACK = "/usr/share/fonts/truetype/noto/NotoSans-Black.ttf"


def F(path, size):
    return ImageFont.truetype(path, int(size * S))


def rect(d, x, y, x2, y2, **kw):
    d.rectangle([x * S, y * S, x2 * S, y2 * S], **kw)


def rrect(d, x, y, x2, y2, r, **kw):
    d.rounded_rectangle([x * S, y * S, x2 * S, y2 * S], radius=r * S, **kw)


def line(d, pts, **kw):
    d.line([(x * S, y * S) for x, y in pts], **kw)


def poly(d, pts, **kw):
    d.polygon([(x * S, y * S) for x, y in pts], **kw)


def dot(d, cx, cy, r, fill):
    d.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], fill=fill)


def ring(d, cx, cy, r, outline, width=2):
    d.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S],
              outline=outline, width=width * S)


def text(d, xy, s, font, fill=INK, anchor="la"):
    d.text((xy[0] * S, xy[1] * S), s, font=font, fill=fill, anchor=anchor)


def wrap(d, s, font, max_w):
    out, cur = [], ""
    for w in s.split():
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=font) / S <= max_w or not cur:
            cur = trial
        else:
            out.append(cur)
            cur = w
    if cur:
        out.append(cur)
    return out


def para(d, x, y, s, font, max_w, fill=INK, leading=18):
    for ln in wrap(d, s, font, max_w):
        text(d, (x, y), ln, font, fill)
        y += leading
    return y


def burst(d, cx, cy, r, fill, width=3):
    for a in range(0, 360, 40):
        line(d, [(cx, cy), (cx + r * math.cos(math.radians(a)),
                            cy + r * math.sin(math.radians(a)))],
             fill=fill, width=width * S)


def kicker_pill(d, x, y, label, color):
    kw = d.textlength(label, font=F(SANS_B, 12)) / S + 18
    rrect(d, x, y, x + kw, y + 22, 6, fill=color)
    text(d, (x + 9, y + 4), label, F(SANS_B, 12), (255, 255, 255))
    return kw


# ---------- drawn scenes ----------

def scene_papua_map(d, x, y, w, h):
    rect(d, x, y, x + w, y + h, fill=(222, 234, 220))
    text(d, (x + 8, y + 5), "PAPUA  •  WAMENA 39 DEAD", F(SANS_B, 11.5), NAVY)
    # island blob
    isl = [(x + 14, y + 52), (x + 46, y + 38), (x + 84, y + 42), (x + 118, y + 56),
           (x + 150, y + 50), (x + 176, y + 66), (x + 168, y + 88), (x + 128, y + 100),
           (x + 84, y + 96), (x + 44, y + 90), (x + 16, y + 74)]
    poly(d, isl, fill=(96, 140, 88))
    poly(d, isl, outline=(60, 100, 55))
    for px, py, lab in [(x + 96, y + 68, "Wamena"), (x + 150, y + 58, "Jayapura")]:
        dot(d, px, py, 6, RED)
        ring(d, px, py, 11, RED)
        text(d, (px, py + 13), lab, F(SANS_B, 10.5), INK, anchor="ma")
    # Kendari inset (Sulawesi, west)
    rrect(d, x + 8, y + h - 30, x + 118, y + h - 6, 5, fill=(255, 253, 248), outline=LINE)
    dot(d, x + 20, y + h - 18, 5, RED)
    text(d, (x + 29, y + h - 25), "Kendari +2 dead", F(SANS_B, 10.5), INK)


def scene_btc_chart(d, x, y, w, h):
    rect(d, x, y, x + w, y + h, fill=(13, 32, 56))
    for i in range(1, 4):
        gy = y + h * i / 4
        line(d, [(x + 8, gy), (x + w - 8, gy)], fill=(60, 90, 125), width=S)
    # $50k dashed line
    fy = y + h * 0.42
    sx = x + 10
    while sx < x + w - 16:
        line(d, [(sx, fy), (sx + 9, fy)], fill=(255, 255, 255), width=2 * S)
        sx += 16
    text(d, (x + 12, fy + 5), "$50,000", F(SANS_B, 12.5), (255, 255, 255))
    pts = [(x + 14, y + 16), (x + 70, y + 24), (x + 120, y + 34),
           (x + 170, y + 52), (x + 215, y + 78), (x + 255, y + 104),
           (x + w - 40, y + h - 18)]
    line(d, pts, fill=(255, 92, 74), width=5 * S, joint="curve")
    for px, py in pts[::2]:
        dot(d, px, py, 5, (255, 196, 64))
    dot(d, x + w - 40, y + h - 18, 7, (255, 92, 74))
    text(d, (x + w - 12, y + h - 40), "LOW $41,666", F(BLACK, 15), (255, 196, 64), anchor="ra")
    text(d, (x + w - 12, y + h - 21), "23:09 UTC FRI", F(SANS_B, 11), (255, 255, 255), anchor="ra")
    text(d, (x + 12, y + 6), "FRI 4 DEC  •  CLOSE ~$45,500", F(SANS_B, 11.5), (170, 190, 215))


def scene_hormuz(d, x, y, w, h):
    rect(d, x, y, x + w, y + h, fill=(198, 222, 238))
    text(d, (x + 7, y + 5), "STRAIT OF HORMUZ", F(SANS_B, 11), NAVY)
    # land masses: Iran top, Oman bottom
    poly(d, [(x, y + 22), (x + w * 0.62, y + 22), (x + w * 0.72, y + 40),
             (x + w * 0.55, y + 52), (x, y + 58)], fill=(214, 196, 150))
    poly(d, [(x + w * 0.45, y + h), (x + w * 0.58, y + 66), (x + w, y + 60),
             (x + w, y + h)], fill=(214, 196, 150))
    text(d, (x + 10, y + 30), "IRAN", F(SANS_B, 10.5), (120, 95, 50))
    text(d, (x + w - 8, y + h - 13), "OMAN", F(SANS_B, 10.5), (120, 95, 50), anchor="ra")
    # jet
    jx, jy = x + w * 0.52, y + 46
    poly(d, [(jx - 16, jy + 6), (jx + 4, jy - 4), (jx + 18, jy + 2), (jx + 2, jy + 8),
             (jx - 6, jy + 13)], fill=NAVY)
    burst(d, jx + 26, jy + 12, 9, RED, width=2)
    # drone boat + pilot
    bx, by = x + w * 0.62, y + h - 26
    poly(d, [(bx - 20, by + 8), (bx + 20, by + 8), (bx + 13, by + 16), (bx - 13, by + 16)],
         fill=NAVY2)
    rect(d, bx - 7, by - 2, bx + 7, by + 8, fill=NAVY2)
    dot(d, bx - 26, by + 6, 5, RED)
    text(d, (bx - 30, by + 13), "PILOT OK", F(SANS_B, 9.5), RED, anchor="ma")


def scene_kyiv(d, x, y, w, h):
    rect(d, x, y, x + w, y + h, fill=(28, 34, 52))
    base = y + h - 10
    for i, bh in enumerate([34, 52, 27, 58, 40, 30]):
        bx = x + 7 + i * (w - 14) / 6
        rect(d, bx, base - bh, bx + 15, base, fill=(70, 84, 112))
        wy = base - bh + 5
        while wy < base - 5:
            rect(d, bx + 4, wy, bx + 9, wy + 4, fill=(255, 205, 90))
            wy += 10
    line(d, [(x + w - 10, y + 6), (x + w * 0.56, y + h * 0.42)],
         fill=(255, 140, 70), width=4 * S)
    burst(d, x + w * 0.53, y + h * 0.47, 14, (255, 196, 64))
    dot(d, x + w * 0.53, y + h * 0.47, 5, (255, 92, 74))
    rect(d, x + 4, y + 3, x + 88, y + 17, fill=(28, 34, 52))
    text(d, (x + 7, y + 5), "KYIV FRI NIGHT", F(SANS_B, 10), (255, 255, 255))


def scene_tunnel(d, x, y, w, h):
    rect(d, x, y, x + w, y + h, fill=(52, 54, 58))
    # tunnel arch
    d.pieslice([(x + 18) * S, (y + 24) * S, (x + w - 18) * S, (y + h + 30) * S],
               start=180, end=360, fill=(24, 24, 28))
    rect(d, x + 18, y + h * 0.55, x + w - 18, y + h - 10, fill=(24, 24, 28))
    # truck
    tx, ty = x + w * 0.34, y + h - 42
    rect(d, tx, ty, tx + 52, ty + 24, fill=(190, 70, 40))
    rect(d, tx + 52, ty + 8, tx + 68, ty + 24, fill=(150, 150, 155))
    dot(d, tx + 12, ty + 27, 5, (15, 15, 15))
    dot(d, tx + 56, ty + 27, 5, (15, 15, 15))
    burst(d, tx + 26, ty - 6, 15, (255, 140, 40), width=4)
    dot(d, tx + 26, ty - 6, 6, RED)
    # smoke
    for i, (sx, sy, sr) in enumerate([(0.30, 0.34, 10), (0.48, 0.28, 12), (0.64, 0.34, 9)]):
        d.ellipse([(x + w * sx - sr) * S, (y + h * sy - sr) * S,
                   (x + w * sx + sr) * S, (y + h * sy + sr) * S], fill=(120, 120, 125))
    rect(d, x + 4, y + 3, x + 74, y + 17, fill=(52, 54, 58))
    text(d, (x + 7, y + 5), "G15 TUNNEL", F(SANS_B, 10), (255, 255, 255))


def scene_bars(d, x, y, w, h):
    rect(d, x, y, x + w, y + h, fill=(13, 32, 56))
    text(d, (x + w / 2, y + 4), "FRIDAY CLOSE", F(SANS_B, 10.5), (255, 255, 255), anchor="ma")
    bars = [("NASDAQ", -2.37), ("S&P 500", -1.47), ("NVIDIA", -7.8), ("ORACLE", -9.44)]
    base = y + 22
    for i, (lab, val) in enumerate(bars):
        by = base + i * 15
        text(d, (x + 7, by + 1), lab, F(SANS_B, 9.5), (200, 215, 235))
        bw = abs(val) / 10.0 * (w - 112)
        rect(d, x + 72, by + 2, x + 72 + bw, by + 10, fill=(255, 92, 74))
        text(d, (x + w - 6, by + 1), f"{val:.2f}%" if abs(val) < 3 else f"{val:.1f}%",
             F(SANS_B, 9.5), (255, 196, 64), anchor="ra")


def scene_gavel(d, x, y, w, h):
    rect(d, x, y, x + w, y + h, fill=(238, 230, 214))
    cx, cy = x + w / 2, y + h / 2 + 6
    line(d, [(cx - 30, cy + 22), (cx + 12, cy - 14)], fill=(120, 78, 38), width=9 * S)
    rrect(d, cx + 1, cy - 31, cx + 41, cy - 10, 5, fill=(150, 100, 48))
    rrect(d, cx - 44, cy + 23, cx + 29, cy + 32, 4, fill=(90, 60, 30))
    text(d, (x + w / 2, y + 5), "6 MO + $2.25M", F(SANS_B, 11), NAVY, anchor="ma")


def scene_factory(d, x, y, w, h):
    rect(d, x, y, x + w, y + h, fill=(232, 226, 216))
    base = y + h - 10
    rect(d, x + 9, base - 30, x + w - 9, base, fill=(120, 118, 112))
    rect(d, x + 16, base - 54, x + 27, base - 30, fill=(100, 98, 92))
    rect(d, x + w - 29, base - 49, x + w - 18, base - 30, fill=(100, 98, 92))
    burst(d, x + w / 2, base - 36, 12, (255, 140, 40), width=3)
    dot(d, x + w / 2, base - 36, 5, RED)
    text(d, (x + w / 2, y + 4), "NO RADIATION", F(SANS_B, 9.5), (40, 110, 60), anchor="ma")


def scene_train(d, x, y, w, h):
    rect(d, x, y, x + w, y + h, fill=(220, 232, 240))
    text(d, (x + w / 2, y + 5), "TO PYONGYANG", F(SANS_B, 10), NAVY, anchor="ma")
    ty = y + h - 32
    rrect(d, x + 9, ty, x + w - 9, ty + 22, 6, fill=NAVY2)
    for i in range(5):
        wx = x + 18 + i * (w - 46) / 5
        rect(d, wx, ty + 5, wx + 11, ty + 12, fill=(255, 220, 120))
    line(d, [(x + 5, ty + 28), (x + w - 5, ty + 28)], fill=(60, 60, 60), width=3 * S)


def scene_road(d, x, y, w, h):
    rect(d, x, y, x + w, y + h, fill=(226, 232, 222))
    poly(d, [(x + w * 0.36, y + h), (x + w * 0.64, y + h),
             (x + w * 0.55, y + 20), (x + w * 0.45, y + 20)], fill=(70, 70, 70))
    for i in range(3):
        yy = y + h - 12 - i * 20
        line(d, [(x + w / 2, yy), (x + w / 2, yy - 9)], fill=(255, 255, 255), width=3 * S)
    burst(d, x + w * 0.74, y + h * 0.4, 13, RED)
    dot(d, x + w * 0.74, y + h * 0.4, 4, GOLD)
    text(d, (x + 7, y + 5), "AIRPORT RD", F(SANS_B, 11.5), NAVY)


# ---------- page ----------

def card(d, x, y, w, h, kicker, color, head, body, src, scene=None):
    rrect(d, x, y, x + w, y + h, 10, fill=CARD, outline=LINE, width=2 * S)
    kicker_pill(d, x + 12, y + 10, kicker, color)
    if scene:
        scene(d, x + w - 128, y + 10, 116, 78)
    hy = y + 39
    head_w = w - 146 if scene else w - 24
    for ln in wrap(d, head, F(SERIF_B, 21), head_w)[:3]:
        text(d, (x + 12, hy), ln, F(SERIF_B, 21))
        hy += 25
    by = max(hy + 2, y + 94)
    para(d, x + 12, by, body, F(SANS, 13), w - 24, (40, 38, 34), leading=15.5)
    text(d, (x + 12, y + h - 16), src, F(SANS_B, 10), GREY)


def mini_story(d, x, y, w, head, body, scene):
    """One brief inside a two-story card: text column left, icon right."""
    scene(d, x + w - 104, y, 92, 60)
    hy = y
    for ln in wrap(d, head, F(SERIF_B, 19), w - 116)[:2]:
        text(d, (x + 12, hy), ln, F(SERIF_B, 19))
        hy += 23
    end = para(d, x + 12, hy + 1, body, F(SANS, 12.5), w - 116, INK, leading=15)
    return max(end, y + 64)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    rect(d, 0, 0, 1024, 10, fill=RED)
    text(d, (28, 18), "THE WORLD TODAY", F(SERIF_B, 52))
    text(d, (30, 80), "Friday's world news on one page: every number checked, every claim labelled.", F(SERIF, 18), GREY)
    rrect(d, 650, 16, 996, 104, 10, fill=NAVY)
    text(d, (823, 24), "Friday", F(SANS_B, 20), (255, 220, 130), anchor="ma")
    text(d, (823, 48), "4 December 2026", F(BLACK, 31), (255, 255, 255), anchor="ma")
    line(d, [(28, 114), (996, 114)], fill=INK, width=3 * S)

    # ---- Lead: Papua (left) ----
    rrect(d, 28, 124, 628, 382, 12, fill=CARD, outline=LINE, width=2 * S)
    kicker_pill(d, 44, 136, "INDONESIA  •  UNREST", RED)
    text(d, (612, 140), "TOLL UPDATED FRI 11:50 UTC", F(SANS_B, 11), GREY, anchor="ra")
    hy = 164
    for ln in wrap(d, "Papua unrest toll rises to 64 dead", F(SERIF_B, 37), 356):
        text(d, (44, hy), ln, F(SERIF_B, 37))
        hy += 42
    scene_papua_map(d, 414, 164, 198, 122)
    para(d, 44, hy + 2,
         "Police raised the toll Friday: 62 dead in Papua, 39 in Wamena, plus 2 students in Kendari. "
         "Violence followed the 1 Dec independence-anniversary events.",
         F(SANS, 14), 356, INK, leading=17)
    # stats row
    line(d, [(44, 310), (612, 310)], fill=LINE, width=2 * S)
    sy = 316
    for i, (num, lab) in enumerate([("64", "DEAD IN TOTAL"), ("69", "WOUNDED: 54 + 2 + 13"), ("11,111", "DISPLACED")]):
        sx = 44 + i * 190
        text(d, (sx, sy), num, F(BLACK, 29), RED)
        text(d, (sx, sy + 33), lab, F(SANS_B, 10.5), GREY)
    text(d, (612, 364), "Source: Indonesian police via AP, Reuters", F(SANS_B, 10.5), GREY, anchor="ra")

    # ---- Co-lead: Bitcoin (right) ----
    rrect(d, 642, 124, 996, 382, 12, fill=NAVY)
    text(d, (658, 136), "MARKETS  •  FLASH CRASH", F(SANS_B, 13), (255, 220, 130))
    hy = 158
    for ln in ["Bitcoin crashes", "to $41,666"]:
        text(d, (658, hy), ln, F(SERIF_B, 33), (255, 255, 255))
        hy += 38
    scene_btc_chart(d, 658, 242, 322, 94)
    text(d, (658, 344), "Broke $50,000 ~19:00 UTC  •  Fear & Greed: Alternative.me 6 Fri", F(SANS_B, 11), (255, 255, 255))
    text(d, (658, 360), "Sources: Bitstamp, Finnhub, Bitcoin.com News", F(SANS_B, 10.5), (170, 190, 215))

    # ---- Row 2: three war / disaster cards ----
    cw, ch, gap = 313, 218, 12
    y2 = 392
    card(d, 28, y2, cw, ch, "HORMUZ  •  WAR", (150, 90, 10),
         "US F-16 down near Hormuz; pilot rescued",
         "The jet fell Friday near the Strait of Hormuz. The pilot ejected off Oman and was picked up by an uncrewed boat, then rescuers. "
         "CENTCOM: pilot well, cause investigated. Two CNN sources cite early signs of a shoot-down; unconfirmed.",
         "CENTCOM via CNN; WSJ; Reuters", scene_hormuz)
    card(d, 28 + cw + gap, y2, cw, ch, "KYIV  •  WAR", RED,
         "Kyiv hit again: 2 dead, 12 wounded",
         "Russian ballistic missiles struck Kyiv Friday night. Mayor Klitschko: 2 killed, 12 wounded, incl. two 16-year-olds. "
         "The military administration said at least 11 wounded; drone debris hurt 4 in the centre.",
         "Reuters; Mayor Klitschko", scene_kyiv)
    card(d, 28 + 2 * (cw + gap), y2, cw, ch, "NINGDE  •  DISASTER", (90, 90, 90),
         "Tunnel fire kills 26 in Ningde",
         "A semi-trailer burned in the Jikeng Tunnel, G15 at Fuding, Ningde, Fujian, about 15:50 UTC Friday, trapping cars behind it. "
         "26 died: 22 at the scene, 4 in hospital; 10 survived, most overcome by smoke.",
         "Xinhua, CCTV, AP; Beijing News update", scene_tunnel)

    # ---- Row 3: markets + briefs ----
    y3 = y2 + ch + 10
    card(d, 28, y3, cw, ch, "WALL ST  •  CLOSE", NAVY2,
         "Nvidia leads Wall St sharply lower",
         "Nasdaq -2.37% to 24,186.78; S&P 500 -1.47% to 7,297.07; Dow -396. Nvidia -7.8% to $138.81 on a reported delayed 10-Q; "
         "WSJ: OpenAI missed its Q4 revenue target. US jobs -6,000 vs +90,000 expected.",
         "Reuters close; WSJ on OpenAI", scene_bars)
    # US / Russia briefs card (two mini stories)
    x = 28 + cw + gap
    rrect(d, x, y3, x + cw, y3 + ch, 10, fill=CARD, outline=LINE, width=2 * S)
    kicker_pill(d, x + 12, y3 + 10, "US  •  RUSSIA BRIEFS", NAVY2)
    ey = mini_story(d, x, y3 + 40, cw, "Bolton jailed: 6 months",
                    "Bolton, 78: 6 months + $2.25m fine Friday, Maryland, classified diary material. Reports 8 Feb 2027. CNN, WSJ.",
                    scene_gavel)
    line(d, [(x + 12, ey + 4), (x + cw - 12, ey + 4)], fill=LINE, width=2 * S)
    mini_story(d, x, ey + 11, cw, "Sarov blast kills 5",
               "Gunpowder self-detonated Thu 3 Dec night, announced Fri. Five staff dead; no radiation threat. WSJ, AP.",
               scene_factory)
    # Asia / Beirut briefs card
    x = 28 + 2 * (cw + gap)
    rrect(d, x, y3, x + cw, y3 + ch, 10, fill=CARD, outline=LINE, width=2 * S)
    kicker_pill(d, x + 12, y3 + 10, "ASIA  •  LEBANON BRIEFS", (40, 110, 60))
    ey = mini_story(d, x, y3 + 40, cw, "Kim home from China",
                    "Kim returned early Friday from his 1-3 Dec China visit: Xi talks, Tianjin tour. KCNA via AP.",
                    scene_train)
    line(d, [(x + 12, ey + 4), (x + cw - 12, ey + 4)], fill=LINE, width=2 * S)
    mini_story(d, x, ey + 11, cw, "Beirut grenade: 3 hurt",
               "Grenade hit airport-road patrol Thu 3 Dec night, confirmed Fri. Week: 1 dead Tue, 5 wounded. Al Jazeera.",
               scene_road)

    # ---- Bottom strip: more of Friday ----
    ty = y3 + ch + 10
    rrect(d, 28, ty, 996, ty + 126, 10, fill=INK)
    text(d, (48, ty + 8), "MORE ON FRIDAY  •  ALL REPORTED 4 DEC", F(SANS_B, 13), (255, 220, 130))
    briefs = [
        ("CHIPS", "TSMC adds $100bn in Arizona; US plan now $365bn, 12 fabs. Reuters"),
        ("GAZA", "500 peace troops could deploy in 60 days, first to Rafah. AP"),
        ("INDIA", "Parliament passes 33% women's quota bills; upper house 177-65."),
        ("CLIMATE", "WMO: strongest El Nino since 1950, Pacific +3.6C above normal."),
        ("CHESS", "Sindarov leads Gukesh 5.5-3.5 in Geneva; Game 9 drawn, 41 moves."),
        ("MARKETS", "India RBI +50bp to 6%. Nikkei -2.7%. Lagarde to chair WEF."),
    ]
    col_w = 316
    for i, (k, v) in enumerate(briefs):
        cx = 48 + (i % 3) * col_w
        cy = ty + 29 + (i // 3) * 46
        text(d, (cx, cy), k, F(SANS_B, 12), (255, 140, 120))
        yy = cy + 15
        for ln in wrap(d, v, F(SANS, 12), 300)[:2]:
            text(d, (cx, yy), ln, F(SANS, 12), (240, 240, 240))
            yy += 14

    out = img.resize((1024, 1024), Image.LANCZOS)
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    out.save(path, optimize=True)
    print(f"saved {path} ({os.path.getsize(path)} bytes), strip bottom {ty + 126}")


if __name__ == "__main__":
    main()
