#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news image (1024x1024 PNG) with PIL.
Every story verified live on 3 Dec 2026: Houthi/Riyadh (Reuters),
Eisenkot (Reuters), Nepal (AFP), Huang (Al Jazeera/Reuters), Gaza
rescuers (Muslim Network TV), Kim visit ends (Reuters/Wikipedia)."""
import math
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (13, 25, 43)          # deep navy
PANEL = (22, 40, 63)       # card navy
PANEL_LINE = (38, 64, 96)
GOLD = (242, 193, 78)
WHITE = (245, 247, 250)
MUTED = (176, 190, 205)
FAINT = (120, 136, 156)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def star(cx, cy, r_out, r_in, n=5, rot=-90):
    pts = []
    for i in range(2 * n):
        r = r_out if i % 2 == 0 else r_in
        a = math.radians(rot + i * 180.0 / n)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def burst(cx, cy, r_out, r_in, n=8, rot=-90):
    return star(cx, cy, r_out, r_in, n, rot)


# (accent, icon, headline, summary)
STORIES = [
    ((228, 87, 46), "burst",
     "HOUTHI MISSILE DEBRIS HITS RIYADH",
     "Debris from an intercepted Houthi missile wounds four in an office tower."),
    ((242, 193, 78), "capitol",
     "EISENKOT BID TO OUST NETANYAHU",
     "Allies break with Bennett and revive his bid to form a government."),
    ((46, 196, 182), "mountain",
     "NEPAL FLOOD TOLL JUMPS TO 5,366",
     "3,915 people missing since the August glacial flood are formally declared dead."),
    ((118, 185, 0), "chip",
     "HUANG FACES SENATE OVER CHIPS",
     "Nvidia chief testifies as U.S. lawmakers probe how its AI chips reached China."),
    ((76, 201, 240), "rain",
     "GAZA RESCUERS OVERWHELMED",
     "Crews answer 558 of 3,100 calls as floods swamp tents and wards."),
    ((239, 71, 111), "flag",
     "KIM'S STATE VISIT TO CHINA ENDS",
     "First such visit by a North Korean leader in 44 years ends in Tianjin."),
]


def draw_icon(d, kind, x, y, s, color):
    """Draw a simple icon of size s inside the box at (x, y)."""
    cx, cy = x + s // 2, y + s // 2
    if kind == "capitol":
        d.ellipse([cx - 13, cy - 30, cx + 13, cy - 6], fill=color)
        d.rectangle([cx - 20, cy - 8, cx + 20, cy - 2], fill=color)
        for dx in (-16, -6, 4, 14):
            d.rectangle([cx + dx, cy - 2, cx + dx + 4, cy + 22], fill=color)
        d.rectangle([cx - 24, cy + 22, cx + 24, cy + 28], fill=color)
        d.rectangle([cx - 2, cy - 40, cx + 2, cy - 30], fill=color)
    elif kind == "burst":
        d.polygon(burst(cx, cy, 34, 14), fill=color)
        d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=BG)
        d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(255, 220, 120))
    elif kind == "mountain":
        d.polygon([(x + 2, y + s - 8), (x + 26, y + 8), (x + 50, y + s - 8)], fill=color)
        d.polygon([(x + 26, y + 8), (x + 34, y + 20), (x + 20, y + 20)], fill=WHITE)
        d.polygon([(x + 34, y + s - 8), (x + 56, y + 22), (x + 72, y + s - 8)], fill=(color[0] // 2 + 40, color[1] // 2 + 40, color[2] // 2 + 40))
        for wy in (s - 2, s + 6):
            d.arc([x + 4, y + wy - 8, x + 68, y + wy + 8], 0, 180, fill=(120, 180, 220), width=3)
    elif kind == "chip":
        d.rectangle([x + 12, y + 12, x + s - 12, y + s - 12], outline=color, width=4)
        d.rectangle([x + 26, y + 26, x + s - 26, y + s - 26], fill=color)
        for i in range(3):
            px = x + 20 + i * 16
            d.rectangle([px, y + 2, px + 6, y + 12], fill=color)
            d.rectangle([px, y + s - 12, px + 6, y + s - 2], fill=color)
            py = y + 20 + i * 16
            d.rectangle([x + 2, py, x + 12, py + 6], fill=color)
            d.rectangle([x + s - 12, py, x + s - 2, py + 6], fill=color)
    elif kind == "boat":
        d.polygon([(x + 8, y + 40), (x + 64, y + 40), (x + 56, y + 56), (x + 16, y + 56)], fill=color)
        d.rectangle([cx - 2, y + 10, cx + 2, y + 40], fill=color)
        d.polygon([(cx + 2, y + 12), (cx + 2, y + 38), (cx + 26, y + 38)], fill=(255, 255, 255))
        for wy in (64, 74):
            d.arc([x + 2, y + wy - 8, x + 36, y + wy + 8], 0, 180, fill=(120, 180, 220), width=3)
            d.arc([x + 36, y + wy - 8, x + 70, y + wy + 8], 0, 180, fill=(120, 180, 220), width=3)
    elif kind == "rain":
        d.ellipse([x + 8, y + 14, x + 40, y + 38], fill=color)
        d.ellipse([x + 28, y + 8, x + 62, y + 36], fill=color)
        d.ellipse([x + 44, y + 16, x + 70, y + 38], fill=color)
        d.rectangle([x + 8, y + 30, x + 70, y + 38], fill=color)
        for dx in (16, 34, 52):
            d.line([x + dx, y + 48, x + dx - 6, y + 64], fill=(120, 180, 220), width=4)
    elif kind == "flag":
        d.ellipse([cx - 32, cy - 32, cx + 32, cy + 32], outline=color, width=4)
        d.polygon(star(cx, cy, 20, 8), fill=color)
        d.arc([cx - 26, cy - 6, cx + 26, cy + 26], 200, 340, fill=(255, 255, 255), width=3)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # subtle top glow line
    d.rectangle([0, 0, W, 6], fill=GOLD)

    # header
    f_kicker = font(FB, 30)
    f_date = font(FB, 50)
    f_sub = font(FR, 24)
    d.text((48, 34), "WORLD NEWS  •  THE DAY IN SIX STORIES", font=f_kicker, fill=GOLD)
    d.text((48, 72), "THURSDAY, 3 DECEMBER 2026", font=f_date, fill=WHITE)
    d.text((48, 142), "Six stories that defined the day.",
           font=f_sub, fill=MUTED)
    d.line([48, 186, W - 48, 186], fill=PANEL_LINE, width=2)

    # grid: 2 cols x 3 rows
    gx, gy = 48, 206
    cw, ch, gap = 452, 236, 24
    f_head = font(FB, 27)
    f_body = font(FR, 20)
    for i, (accent, kind, head, body) in enumerate(STORIES):
        col, row = i % 2, i // 2
        x = gx + col * (cw + gap)
        y = gy + row * (ch + gap)
        d.rounded_rectangle([x, y, x + cw, y + ch], radius=14, fill=PANEL)
        d.rectangle([x, y + 14, x + 6, y + ch - 14], fill=accent)
        draw_icon(d, kind, x + 22, y + 18, 76, accent)
        lines = wrap(d, head, f_head, cw - 128)
        ly = y + 20
        for ln in lines[:2]:
            d.text((x + 112, ly), ln, font=f_head, fill=WHITE)
            ly += 34
        blines = wrap(d, body, f_body, cw - 44)
        by = y + 108
        for ln in blines[:3]:
            d.text((x + 22, by), ln, font=f_body, fill=MUTED)
            by += 27

    # footer
    f_foot = font(FR, 18)
    d.line([48, 962, W - 48, 962], fill=PANEL_LINE, width=2)
    d.text((48, 974), "Sources: Reuters  •  AFP  •  Al Jazeera  •  CNN  •  MNTV  —  all events reported 3 Dec 2026",
           font=f_foot, fill=FAINT)

    img.save("entry.png", "PNG")
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
