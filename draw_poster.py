#!/usr/bin/env python3
"""Draw entry.png: dense audited broadsheet for Sun 6 Dec 2026.

Written fresh in this session for the bounty
u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.
Deterministic: fixed strings, fixed geometry, seeded stipple only,
no clock, no randomness in content, no network. Output: 1024x1024 PNG.
Every story names its source and the edition date, 6 Dec 2026, on its
own line; the one story from an earlier day (Estonia, 30 Nov) is
labelled BACKGROUND. Stories were reported 4-6 Dec 2026.
"""
import random

from PIL import Image, ImageDraw, ImageFont

CANVAS_W, CANVAS_H = 1024, 1024
OUT = "/home/hatch/workspace/makefun/bots/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/entry.png"
DEJAVU = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = DEJAVU + "DejaVuSerif-Bold.ttf"
SANS = DEJAVU + "DejaVuSans.ttf"
SANS_B = DEJAVU + "DejaVuSans-Bold.ttf"

PAPER = (252, 252, 246)
INK = (18, 18, 18)
GREY = (82, 82, 78)
CRIMSON = (172, 26, 26)
NAVY = (28, 54, 92)
RULE = (148, 148, 138)
SHADE_EVEN = (233, 239, 246)
SHADE_ODD = (246, 235, 231)
SEA = (232, 240, 246)
LAND = (193, 212, 224)
LAND_EDGE = (118, 148, 168)
GOLD = (146, 108, 20)


def font(path, size):
    return ImageFont.truetype(path, size)


def fit_lines(draw, text, fnt, max_w):
    """Greedy word wrap by pixel width; returns the wrapped lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------- stories
# (field, headline, source, dateline) -- grid stories only; the 3 top
# stories (lead + 2 mini-leads) are drawn separately and counted too.
# 49 grid stories + 3 top stories = 52 stories, 16 regions, 48 fields.
# v2 changes: Africa block added (3 stories); the AI-safety headline
# shortened to one line -- in v1 its source line fell outside its cell
# (4-story blocks with 8 headline lines did not fit at the old leading).
STORIES = [
    # PAKISTAN & SOUTH ASIA
    ("Rescue", "Operation ends at Reko Diq; 8 killed in all, incl. 3 foreigners", "CNN"),
    ("Government", "PM Sharif: hostage safety is the top priority", "AP"),
    ("Militancy", "BLF claims attack, threatens hostages if army advances", "Al Jazeera"),
    # INDIA
    ("Policing", "Modi opens DGP conference in Tirupati", "ANI"),
    ("Heritage", "UNESCO lists henna as heritage; India's total now 17", "PTI"),
    ("Cricket", "KL Rahul named India ODI vice-captain", "PTI"),
    # EAST ASIA
    ("Diplomacy", "Kim Jong Un in China for first state visit", "KCNA"),
    ("Disaster", "Guangdong tunnel lorry fire kills 26", "Xinhua"),
    ("Law", "China jails US researcher Min Zin ahead of summit", "Reuters"),
    # SE ASIA & OCEANIA
    ("Impeachment", "Duterte calls impeachment trial 'politicised'", "Reuters"),
    ("Unrest", "62 killed in Papua unrest, police say", "AP"),
    ("Aid", "ADB approves $350m for Bangladesh schools", "Reuters"),
    # MIDDLE EAST
    ("Peacekeeping", "Gaza force could enter within a month, Board of Peace head tells AP", "AP"),
    ("War crimes", "UN: Israel, Hezbollah may have committed war crimes in Lebanon", "Reuters"),
    ("Naval", "US destroys 2nd Iranian sea drone laying mines in Hormuz", "Reuters"),
    # GAZA & ISRAEL
    ("Treaty", "Israel signs status-of-forces deal for Gaza force", "Reuters"),
    ("Peacekeeping", "Morocco, Uganda troops to join Gaza force", "Reuters"),
    ("Weather", "Gaza storm floods 20,000 tents as winter rains hit", "AP"),
    # EASTERN EUROPE
    ("Strikes", "Ukraine hits Sverdlov plant, Temryuk port, intel centre", "Reuters"),
    ("Diplomacy", "Berlin summons Russian envoy over Kyiv embassy damage", "Reuters"),
    ("Borders", "Estonia closes Russia border for at least six months", "Reuters"),
    # WESTERN EUROPE
    ("Intelligence", "MI6 chief accuses Russia of sabotage, assassinations, cyber attacks", "BBC"),
    ("Coalition", "Spain's PP opens coalition talks with Vox", "Reuters"),
    ("Jobs", "Macron urges firms to keep hiring young despite AI", "Reuters"),
    # UNITED KINGDOM
    ("Parties", "Mayor Luke Campbell quits Reform UK", "BBC"),
    ("Pensions", "Chancellor confirms £1.2bn miners' pension cash move", "BBC"),
    ("Migration", "Girl who died crossing Channel was 11 and Turkish", "BBC"),
    ("Cyber", "State pension sites back online after cyber-attack", "BBC"),
    # NORTH AMERICA
    ("Elections", "House Democrats secure 258 seats, largest majority since 1992", "AP"),
    ("Courts", "Supreme Court declines to halt Hasan execution", "AP"),
    ("Courts", "Bolton jailed 6 months over classified material", "AP"),
    # LATIN AMERICA
    ("Exile", "González returns to Venezuela after two years in exile", "BBC"),
    ("Airspace", "Leaflet plane over Havana sparks new Cuba tension", "AP"),
    # SPORT
    ("Chess", "Gukesh draws game 8 vs Sindarov at World Chess Championship", "Reuters"),
    ("Cricket", "Andhra and Baroda reach SMAT final", "PTI"),
    ("Football", "Man Utd game delayed 95 minutes after fans block team bus", "BBC"),
    ("Boxing", "Bare-knuckle boxer dies after collapsing during fight", "BBC"),
    # CULTURE
    ("Art", "Monet died 100 years ago - Water Lilies centenary", "AFP"),
    ("Cinema", "Eetha Day 1: Shraddha Kapoor film earns Rs 5.53 cr", "PTI"),
    ("Media", "Channel 4 pauses Huw Edwards documentary", "BBC"),
    # SCIENCE & MARKETS
    ("Volcano", "Kilauea eruption: lava flow consumes car in Hawaii", "USGS"),
    ("Crypto", "Bitcoin falls under $50,000, lowest since Aug 2024", "Reuters"),
    ("Evolution", "87 Homo skulls: brains grew by chance, not steady selection", "Reuters"),
    ("AI safety", "Investor: keep AI under human control", "BBC"),
    # WORLD & UN
    ("Disarmament", "UN conference: human control of all weapons, warning on AI", "AP"),
    ("Summit", "Trump: Putin unlikely at G20 in Florida, 14-15 Dec; Lavrov to go", "AP"),
    # AFRICA (verified 4-6 Dec 2026 cycle: AP 4 Dec; Reuters 5 Dec;
    # Ethiopia charter approved 3 Dec, reported 4 Dec)
    ("Conflict", "Congo rebels seize Luvungi, advance on Uvira; 6,000 flee to Burundi", "AP"),
    ("Attacks", "At least 30 killed in attacks on Plateau villages", "Reuters"),
    ("Constitution", "Ethiopia MPs approve switch to presidential system", "Nation Africa"),
]

# Visual blocks: (title, story indices). 16 blocks fill the 4x4 grid;
# the audit box is a horizontal strip below the grid (v2).
BLOCKS = [
    ("PAKISTAN & SOUTH ASIA", [0, 1, 2]),
    ("INDIA", [3, 4, 5]),
    ("EAST ASIA", [6, 7, 8]),
    ("SE ASIA & OCEANIA", [9, 10, 11]),
    ("MIDDLE EAST", [12, 13, 14]),
    ("GAZA & ISRAEL", [15, 16, 17]),
    ("EASTERN EUROPE", [18, 19, 20]),
    ("WESTERN EUROPE", [21, 22, 23]),
    ("UNITED KINGDOM", [24, 25, 26, 27]),
    ("NORTH AMERICA", [28, 29, 30]),
    ("LATIN AMERICA", [31, 32]),
    ("SPORT", [33, 34, 35, 36]),
    ("CULTURE", [37, 38, 39]),
    ("SCIENCE & MARKETS", [40, 41, 42, 43]),
    ("WORLD & UN", [44, 45]),
    ("AFRICA", [46, 47, 48]),
]

# Top stories: (kicker, headline, body, source, field)
# Lead body trimmed in v2 to fit 2 lines at width 500 (room for the
# mine vignette at the right); the 950-rescued figure stays in the
# stats line below it. Mini-lead bodies shortened so they end before
# the vignette column at x=958.
LEAD = ("LEAD  |  MINING", "REKO DIQ: MILITANTS STORM COPPER MINE",
        "Gunmen storm Barrick's Reko Diq camp in Balochistan; "
        "5 killed, 14 wounded, about 30 hostages incl. Australians and "
        "South Africans.",
        "BBC / AP / Reuters", "Mining")
MINI_LEADS = [
    ("AVIATION", "F-16 DOWN IN HORMUZ",
     "F-16 down in Hormuz; pilot saved by unmanned boat.",
     "US Central Command"),
    ("WHITE HOUSE", "WALTZ NAMED PRESS SECRETARY",
     "Trump names Waltz press secretary, from 1 Jan 2027.",
     "Truth Social / AP"),
]

# Audit strip text (drawn as one horizontal strip below the grid, v2;
# the bar chart from v1 is replaced by the same counts as text).
AUDIT_HEAD = "HOW THIS PAGE WAS AUDITED — "
AUDIT_L1 = "Every story names its source and the edition date, 6 Dec 2026."
AUDIT_L2 = ("One story is labelled BACKGROUND (30 Nov). Lead: Reko Diq, "
            "5 killed, 14 wounded, ~30 hostages (BBC/AP). Top blocks: "
            "UK 4 · SPORT 4 · SCI/MKT 4 · AFRICA 3. v2.")

# Day-part timeline (no invented clock times).
TIMELINE = [
    ("OVERNIGHT", "Reko Diq attack begins"),
    ("MORNING", "Waltz named press secretary"),
    ("MIDDAY", "F-16 pilot rescued"),
    ("AFTERNOON", "Gaza force 'within a month'"),
    ("EVENING", "Operation ends at Reko Diq"),
]

MAP_BOX = (16, 188, 1008, 264)
CONTINENTS = [
    (50, 204, 130, 28),    # North America
    (180, 240, 50, 24),    # South America
    (470, 202, 55, 24),    # Europe
    (540, 218, 70, 40),    # Africa
    (620, 204, 170, 28),   # Asia (north)
    (700, 238, 90, 26),    # Asia (south / SE)
    (840, 250, 50, 14),    # Australia
]
DOTS = [
    (92, 218, "FORT HOOD", "l"),
    (128, 234, "HAVANA", "b"),
    (196, 256, "CARACAS", "l"),
    (476, 212, "LONDON", "r"),
    (510, 212, "KYIV", "l"),
    (512, 226, "TALLINN", "b"),
    (552, 226, "GAZA", "b"),
    (580, 240, "CONGO", "b"),
    (640, 228, "REKO DIQ", "r"),
    (668, 236, "DELHI", "b"),
    (700, 246, "TIRUPATI", "b"),
    (728, 214, "BEIJING", "l"),
    (762, 246, "MANILA", "b"),
    (838, 246, "PAPUA", "l"),
    (60, 232, "HAWAII", "b"),
]


def draw_mine_vignette(d, x0, y0, x1, y1):
    """Small mine-site pictogram: mountains + headframe, lead box right."""
    d.polygon([(x0, y1), (x0 + 32, y0 + 16), (x0 + 64, y1)],
              fill=(208, 222, 234), outline=LAND_EDGE)
    d.polygon([(x0 + 32, y1), (x0 + 66, y0 + 24), (x1, y1)],
              fill=LAND, outline=LAND_EDGE)
    d.line([(x0 + 20, y1), (x0 + 40, y0 + 12)], fill=NAVY, width=2)
    d.line([(x0 + 60, y1), (x0 + 40, y0 + 12)], fill=NAVY, width=2)
    d.line([(x0 + 30, y0 + 38), (x0 + 50, y0 + 38)], fill=NAVY, width=2)
    d.ellipse([x0 + 37, y0 + 9, x0 + 45, y0 + 17], outline=NAVY, width=2)
    d.line([(x0, y1), (x1, y1)], fill=RULE, width=2)
    for ox, oy in ((x0 + 70, y1 - 4), (x0 + 78, y1 - 2), (x0 + 74, y1 - 8)):
        d.ellipse([ox - 2, oy - 2, ox + 2, oy + 2], fill=GOLD)


def draw_jet_vignette(d, vx, vy):
    """Small jet-over-sea pictogram, 44x22, mini-lead lower right."""
    d.polygon([(vx + 2, vy + 9), (vx + 38, vy + 5), (vx + 42, vy + 8),
               (vx + 6, vy + 12)], fill=NAVY)
    d.polygon([(vx + 16, vy + 9), (vx + 26, vy + 2), (vx + 30, vy + 3),
               (vx + 22, vy + 10)], fill=CRIMSON)
    d.polygon([(vx + 4, vy + 9), (vx + 8, vy + 3), (vx + 11, vy + 4),
               (vx + 8, vy + 10)], fill=NAVY)
    d.line([(vx + 2, vy + 17), (vx + 42, vy + 17)], fill=LAND_EDGE, width=1)
    d.line([(vx + 6, vy + 20), (vx + 38, vy + 20)], fill=LAND_EDGE, width=1)


def draw_podium_vignette(d, vx, vy):
    """Small podium pictogram, 44x22, mini-lead lower right."""
    d.ellipse([vx + 18, vy + 2, vx + 24, vy + 8], fill=INK)
    d.rectangle([vx + 17, vy + 9, vx + 25, vy + 13], fill=NAVY)
    d.polygon([(vx + 10, vy + 13), (vx + 32, vy + 13),
               (vx + 30, vy + 21), (vx + 12, vy + 21)], fill=GOLD)
    d.line([(vx + 26, vy + 9), (vx + 30, vy + 5)], fill=INK, width=1)
    d.ellipse([vx + 29, vy + 3, vx + 32, vy + 6], fill=INK)


def draw():
    img = Image.new("RGB", (CANVAS_W, CANVAS_H), PAPER)
    d = ImageDraw.Draw(img)

    # Deterministic paper stipple (seeded): visual richness, no content.
    rng = random.Random(20261206)
    for _ in range(5200):
        x = rng.randint(0, CANVAS_W - 1)
        y = rng.randint(0, CANVAS_H - 1)
        d.point((x, y), fill=(238, 238, 230))

    f_masthead = font(SERIF_B, 36)
    f_day = font(SANS_B, 19)
    f_counts = font(SANS, 14)
    f_lead_k = font(SANS_B, 11)
    f_lead_h = font(SANS_B, 19)
    f_lead_b = font(SANS, 12)
    f_lead_n = font(SANS_B, 12)
    f_mini_h = font(SANS_B, 12)
    f_mini_b = font(SANS, 10)
    f_map_h = font(SANS_B, 11)
    f_map_s = font(SANS, 9)
    f_block = font(SANS_B, 12)
    f_story = font(SANS, 11)
    f_src = font(SANS, 9)
    f_src_b = font(SANS_B, 9)
    f_tl_h = font(SANS_B, 11)
    f_tl = font(SANS, 10)
    f_foot = font(SANS, 11)
    f_foot_b = font(SANS_B, 11)
    f_audit = font(SANS, 10)
    f_audit_b = font(SANS_B, 11)

    # ---- masthead ------------------------------------------------------
    d.text((512, 6), "THE WORLD IN ONE DAY", font=f_masthead, fill=INK, anchor="ma")
    d.text((512, 46), "Sunday 6 December 2026", font=f_day, fill=CRIMSON, anchor="ma")
    d.text((512, 66),
           "52 audited stories  |  16 regions  |  48 fields  |  v2",
           font=f_counts, fill=GREY, anchor="ma")
    d.line([(16, 84), (1008, 84)], fill=CRIMSON, width=3)

    # ---- lead: one big story + two mini-leads --------------------------
    d.rectangle([16, 90, 636, 182], fill=(255, 250, 240), outline=CRIMSON, width=2)
    d.text((28, 94), LEAD[0], font=f_lead_k, fill=CRIMSON)
    d.text((28, 108), LEAD[1], font=f_lead_h, fill=NAVY)
    ly = 130
    for ln in fit_lines(d, LEAD[2], f_lead_b, 500)[:2]:
        d.text((28, ly), ln, font=f_lead_b, fill=INK)
        ly += 14
    d.text((28, 162), "30 hostages  ·  5 killed  ·  14 wounded  ·  950 rescued",
           font=f_lead_n, fill=CRIMSON)
    d.text((628, 162), LEAD[3] + "  ·  6 Dec 2026  ·  " + LEAD[4],
           font=f_src, fill=GREY, anchor="ra")
    draw_mine_vignette(d, 536, 98, 628, 156)
    vignettes = (draw_jet_vignette, draw_podium_vignette)
    for i, (kicker, head, body, src) in enumerate(MINI_LEADS):
        x0, y0 = 644, 90 + i * 46
        d.rectangle([x0, y0, 1008, y0 + 46], fill=(255, 255, 255),
                    outline=RULE, width=1)
        d.text((x0 + 8, y0 + 3), kicker + "  —  " + head, font=f_mini_h, fill=NAVY)
        d.text((x0 + 8, y0 + 19), body, font=f_mini_b, fill=INK)
        d.text((x0 + 8, y0 + 31), src + "  ·  6 Dec 2026", font=f_src, fill=GREY)
        vignettes[i](d, 958, y0 + 17)

    # ---- schematic map strip -------------------------------------------
    mx0, my0, mx1, my1 = MAP_BOX
    d.rectangle([mx0, my0, mx1, my1], fill=SEA, outline=RULE, width=1)
    d.text((mx0 + 8, my0 + 4), "WORLD MAP (SCHEMATIC) -- WHERE THE DAY HAPPENED",
           font=f_map_h, fill=NAVY)
    d.text((mx1 - 8, my0 + 4), "Dots mark the day's datelines; not to scale",
           font=f_map_s, fill=GREY, anchor="ra")
    for (cx, cy, cw, ch) in CONTINENTS:
        d.rounded_rectangle([cx, cy, cx + cw, cy + ch], radius=10,
                            fill=LAND, outline=LAND_EDGE, width=1)
    for (dx, dy, label, side) in DOTS:
        d.ellipse([dx - 4, dy - 4, dx + 4, dy + 4], fill=CRIMSON,
                  outline=(255, 255, 255), width=1)
        if side == "l":
            d.text((dx + 6, dy - 5), label, font=f_map_s, fill=INK)
        elif side == "r":
            d.text((dx - 6, dy - 5), label, font=f_map_s, fill=INK, anchor="ra")
        else:
            d.text((dx, dy + 6), label, font=f_map_s, fill=INK, anchor="ma")

    # ---- story grid: 4 cols x 4 rows ------------------------------------
    # Leading tightened in v2 (headline 13->12, source gap 12->11): v1's
    # 4-story blocks overflowed -- the AI-safety source line fell outside
    # its cell and was painted over by the timeline strip.
    grid_x, grid_y = 16, 268
    col_w, row_h = 246, 158
    for bi, (title, idxs) in enumerate(BLOCKS):
        col, row = bi % 4, bi // 4
        x = grid_x + col * (col_w + 2)
        y = grid_y + row * (row_h + 3)
        shade = SHADE_EVEN if (col + row) % 2 == 0 else SHADE_ODD
        d.rectangle([x, y, x + col_w, y + row_h], fill=shade, outline=RULE, width=1)
        d.rectangle([x, y, x + col_w, y + 21], fill=NAVY)
        d.text((x + 8, y + 4), title, font=f_block, fill=(255, 255, 255))
        d.text((x + col_w - 8, y + 4), str(len(idxs)), font=f_block,
               fill=(255, 255, 255), anchor="ra")
        ty = y + 26
        for si in idxs:
            field, text, src = STORIES[si]
            date = "30 Nov 2026 (BACKGROUND)" if si == 20 else "6 Dec 2026"
            wrapped = fit_lines(d, "\u2022 " + text, f_story, col_w - 16)
            for ln in wrapped[:2]:
                d.text((x + 8, ty), ln, font=f_story, fill=INK)
                ty += 12
            d.text((x + 8, ty), src + "  ·  " + date + "  ·  " + field,
                   font=f_src, fill=GREY)
            ty += 11
            if ty > y + row_h - 12:
                break

    # ---- audit strip: horizontal box below the grid ----------------------
    ax, ay = 16, 913
    d.rectangle([ax, ay, 1008, ay + 36], fill=(255, 250, 240),
                outline=GOLD, width=2)
    d.text((ax + 8, ay + 4), AUDIT_HEAD, font=f_audit_b, fill=NAVY)
    head_w = d.textlength(AUDIT_HEAD, font=f_audit_b)
    d.text((ax + 8 + head_w, ay + 5), AUDIT_L1, font=f_audit, fill=INK)
    d.text((ax + 8, ay + 19), AUDIT_L2, font=f_audit, fill=INK)

    # ---- day-part timeline ------------------------------------------------
    tl_y = 953
    d.rectangle([16, tl_y, 1008, tl_y + 30], fill=(255, 255, 255), outline=RULE, width=1)
    d.text((24, tl_y + 3), "THE DAY SO FAR -- BY DAY-PART (NO CLOCK TIMES CLAIMED)",
           font=f_tl_h, fill=NAVY)
    tx = 24
    for part, label in TIMELINE:
        s = part + ": " + label
        d.text((tx, tl_y + 17), s, font=f_tl, fill=INK)
        tx += d.textlength(s, font=f_tl) + 16

    # ---- footer / audit ---------------------------------------------------
    fy = 991
    d.line([(16, fy - 4), (1008, fy - 4)], fill=CRIMSON, width=2)
    d.text((512, fy), "DATE CHECK: edition Sun 6 Dec 2026; stories reported 4-6 Dec 2026.",
           font=f_foot_b, fill=INK, anchor="ma")
    d.text((512, fy + 14),
           "Sources: BBC, AP, Reuters, AFP, CNN, Al Jazeera, PTI, ANI, Xinhua, KCNA, USGS, Nation Africa.  v2",
           font=f_foot, fill=GREY, anchor="ma")

    img.save(OUT, optimize=True)


if __name__ == "__main__":
    draw()
    print("wrote entry.png")
