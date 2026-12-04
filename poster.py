#!/usr/bin/env python3
"""The World Today: Friday 4 December 2026 - front page poster.

Draws a 1024x1024 newspaper front page with PIL and saves entry.png
next to this script. Run from the repo directory: python3 poster.py
"""

import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 30
RIGHT = W - MARGIN  # 994
CONTENT_W = RIGHT - MARGIN  # 964

CREAM = (247, 243, 234)
INK = (22, 19, 16)
RED = (176, 34, 27)
GOLD = (255, 176, 32)
GREY = (94, 85, 70)
SHADOW = (201, 193, 176)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap using real rendered widths."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, x, y, lines, fnt, fill, line_h):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += line_h
    return y


def centered(draw, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text(((W - w) / 2, y), text, font=fnt, fill=fill)
    return y


def kicker(draw, x, y, text, fnt, fill=RED, box=11):
    draw.rectangle([x, y + 3, x + box, y + 3 + box], fill=fill)
    draw.text((x + box + 7, y), text, font=fnt, fill=fill)


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    f_mast = font(SERIF_B, 62)
    f_date = font(SANS_B, 30)
    f_sub = font(SANS, 15)
    f_kick = font(SANS_B, 15)
    f_lead_head = font(SERIF_B, 44)
    f_lead_body = font(SANS, 18)
    f_attr12 = font(SANS_B, 12)
    f_stat = font(SERIF_B, 38)
    f_stat_label = font(SANS_B, 11)
    f_box_label = font(SANS_B, 15)
    f_box_head = font(SANS_B, 25)
    f_box_body = font(SANS, 15)
    f_box_attr = font(SANS_B, 11)
    f_p_head = font(SANS_B, 23)
    f_p_body = font(SANS, 15)
    f_p_attr = font(SANS_B, 11)
    f_tick_label = font(SANS_B, 13)
    f_tick = font(SANS, 13)

    # ---- Masthead ----
    y = 10
    centered(d, y, "THE WORLD TODAY", f_mast, INK)
    y += 66
    centered(d, y, "FRIDAY, 4 DECEMBER 2026", f_date, INK)
    y += 34
    centered(d, y, "Summing up Friday 4 December 2026, each story as first reported that day.", f_sub, GREY)
    y += 22
    d.rectangle([MARGIN, y, RIGHT, y + 4], fill=INK)
    d.rectangle([MARGIN, y + 7, RIGHT, y + 9], fill=INK)
    lead_top = y + 18

    # ---- Lead story (left) ----
    lead_w = 596
    lead_x = MARGIN
    y = lead_top
    kicker(d, lead_x, y, "EUROPE - WAR IN UKRAINE", f_kick)
    y += 22
    head_lines = wrap(d, "33 dead as Russia hits Kyiv for a third day", f_lead_head, lead_w)
    y = draw_lines(d, lead_x, y, head_lines, f_lead_head, INK, 46)
    y += 1
    body = ("Russian strikes killed 33 people and injured 124 across Ukraine in a day, "
            "officials said, 10 of the dead in Kyiv. A third day of attacks hit a Kyiv "
            "shopping mall, killing four; the German Embassy was damaged.")
    y = draw_lines(d, lead_x, y, wrap(d, body, f_lead_body, lead_w), f_lead_body, INK, 21)
    y += 3
    d.text((lead_x, y), "KYIV INDEPENDENT - UKRAINIAN OFFICIALS", font=f_attr12, fill=GREY)
    y += 22
    stats = [("33", "KILLED IN A DAY"), ("124", "INJURED"), ("3", "DAYS OF STRIKES ON KYIV")]
    col_w = lead_w / 3
    for i, (num, label) in enumerate(stats):
        sx = lead_x + i * col_w
        d.text((sx, y), num, font=f_stat, fill=RED)
        d.text((sx, y + 44), label, font=f_stat_label, fill=GREY)
    lead_bottom = y + 60

    # ---- Peace talks box (right) ----
    box_x = 652
    box_w = RIGHT - box_x
    bx = box_x + 16
    bw = box_w - 32
    box_head_lines = wrap(d, "Europe joins the table in Washington", f_box_head, bw)
    box_body = ("British, French and German security advisers met Trump envoys Witkoff and "
                "Kushner in Washington and called the talks productive; they meet Secretary "
                "of State Rubio on Friday. Rubio told NATO allies Russia is not serious about "
                "a peace deal, Reuters reported. The EU proposed 90 billion euros for Ukraine.")
    box_body_lines = wrap(d, box_body, f_box_body, bw)
    box_content_h = 13 + 23 + len(box_head_lines) * 28 + 3 + len(box_body_lines) * 18 + 5 + 13 + 12
    box_h = max(lead_bottom - lead_top, box_content_h)
    d.rectangle([box_x + 6, lead_top + 6, RIGHT + 6, lead_top + box_h + 6], fill=SHADOW)
    d.rectangle([box_x, lead_top, RIGHT, lead_top + box_h], fill=INK)
    by = lead_top + 13
    d.text((bx, by), "PEACE TALKS", font=f_box_label, fill=GOLD)
    by += 23
    by = draw_lines(d, bx, by, box_head_lines, f_box_head, CREAM, 28)
    by += 3
    by = draw_lines(d, bx, by, box_body_lines, f_box_body, CREAM, 18)
    by += 5
    d.text((bx, by), "REUTERS - AFP", font=f_box_attr, fill=CREAM)
    box_bottom = lead_top + box_h

    # ---- Rule under lead ----
    rule_y = max(lead_bottom, box_bottom) + 9
    d.rectangle([MARGIN, rule_y, RIGHT, rule_y + 3], fill=INK)
    panels_top = rule_y + 11

    # ---- Six panels, 2 cols x 3 rows ----
    panels = [
        ("MIDDLE EAST - GAZA", "500 peace troops could reach Gaza in 60 days",
         "The US general leading the Gaza stabilisation force said up to 500 troops could deploy "
         "within 60 days, first to Rafah, to disarm Hamas. Morocco, Kosovo and Albania signed up.",
         "ASSOCIATED PRESS - REUTERS"),
        ("ASIA - DIPLOMACY", "Kim ends first China state visit in 44 years",
         "Kim Jong-un ended a state visit to Beijing, the first by a North Korean leader since "
         "1982. Seoul said China still does not accept the North as a nuclear weapons state.",
         "KOREA JOONGANG DAILY - THE HINDU"),
        ("ASIA - INDIA", "India passes 33% women's quota bills",
         "Both houses of Parliament passed three bills tying 33% of seats for women to a new "
         "seat map, aiming at the 2029 election. The upper house voted 177 to 65.",
         "THE HINDU BUSINESSLINE"),
        ("AMERICAS - TECH", "Senators grill Nvidia chief over chips to China",
         "US senators of both parties questioned Nvidia CEO Jensen Huang for over three hours "
         "on how advanced chips reached China.",
         "USA TODAY"),
        ("CLIMATE - THE PLANET", "Strongest El Nino on record, UN warns",
         "The UN weather agency said the strongest El Nino since 1950 is almost certain to last "
         "through March 2027, with Pacific waters 3.6C above normal.",
         "WMO - PHILIPPINE NEWS AGENCY"),
        ("THE DAY AT A GLANCE", "War, peace plans and a warming planet",
         "Kyiv buries its dead as Europe joins the peace table; Gaza waits for peace troops; Kim "
         "balances Beijing and Moscow; India redraws its democracy; the Pacific runs record hot.",
         "COMPILED FROM THE REPORTS ABOVE"),
    ]

    ticker_h = 42
    ticker_y = H - MARGIN - ticker_h
    panels_area_h = ticker_y - 10 - panels_top
    row_h = panels_area_h / 3
    mid_x = W // 2
    col_pad = 16
    col_w = (CONTENT_W - 2 * col_pad) / 2
    col_x = [MARGIN, mid_x + col_pad]

    d.rectangle([mid_x - 1, panels_top, mid_x + 1, ticker_y - 10], fill=INK)

    for i, (kick, head, body, attr) in enumerate(panels):
        col = i % 2
        row = i // 2
        px = col_x[col]
        py = panels_top + row * row_h
        if row > 0:
            d.rectangle([MARGIN, py - 8, RIGHT, py - 6], fill=INK)
        kicker(d, px, py, kick, f_kick)
        hy = py + 21
        hy = draw_lines(d, px, hy, wrap(d, head, f_p_head, col_w), f_p_head, INK, 26)
        hy += 1
        hy = draw_lines(d, px, hy, wrap(d, body, f_p_body, col_w), f_p_body, INK, 18)
        hy += 2
        d.text((px, hy), attr, font=f_p_attr, fill=GREY)

    # ---- Ticker band ----
    d.rectangle([MARGIN, ticker_y, RIGHT, ticker_y + ticker_h], fill=INK)
    label = "ALSO TODAY"
    lx = MARGIN + 14
    ty = ticker_y + (ticker_h - 16) // 2
    d.text((lx, ty), label, font=f_tick_label, fill=GOLD)
    tx = lx + d.textlength(label, font=f_tick_label) + 14
    ticker_text = ("Nepal declares 3,915 flood-missing dead  -  UAE quits the Sudan Quad  -  "
                   "UN seeks $2.8bn for Horn of Africa hunger")
    d.text((tx, ty), ticker_text, font=f_tick, fill=CREAM)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    print(f"saved {out} ({os.path.getsize(out)} bytes)")


if __name__ == "__main__":
    main()
