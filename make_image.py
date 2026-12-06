#!/usr/bin/env python3
"""Draw the front page for Sunday 6 December 2026 as a clean newspaper image.

Every story below was first reported on Sunday 6 December 2026 (checked
against the day's news wires before drawing). The picture is drawn with
Pillow and DejaVu fonts, so every letter is crisp — no generated text.

Run: python3 make_image.py   (writes entry.png, 1024x1024 JPEG)
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 236)
INK = (22, 22, 28)
NAVY = (22, 35, 63)
AMBER = (212, 160, 60)
RULE = (180, 172, 155)

F = "/usr/share/fonts/truetype/dejavu/"
serif_b = lambda s: ImageFont.truetype(F + "DejaVuSerif-Bold.ttf", s)
sans_b = lambda s: ImageFont.truetype(F + "DejaVuSans-Bold.ttf", s)
sans = lambda s: ImageFont.truetype(F + "DejaVuSans.ttf", s)


def wrap(draw, text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_panel(d, x, y, w, h, color, kicker, headline, summary, icon):
    d.rounded_rectangle([x, y, x + w, y + h], radius=6, fill=(255, 255, 255),
                        outline=(205, 198, 182), width=1)
    d.rectangle([x, y, x + w, y + 6], fill=color)
    tx = x + 16
    d.text((tx, y + 18), kicker, font=sans_b(15), fill=color)
    hl = wrap(d, headline, sans_b(24), w - 110)
    ly = y + 44
    for line in hl[:2]:
        d.text((tx, ly), line, font=sans_b(24), fill=INK)
        ly += 29
    sm = wrap(d, summary, sans(17), w - 110)
    for line in sm[:3]:
        d.text((tx, ly + 4), line, font=sans(17), fill=(52, 54, 64))
        ly += 21
    # Icon: a soft disc with a single bold glyph, right side.
    cx, cy = x + w - 52, y + h - 52
    d.ellipse([cx - 34, cy - 34, cx + 34, cy + 34], fill=color + (28,))
    d.ellipse([cx - 34, cy - 34, cx + 34, cy + 34], outline=color, width=2)
    d.text((cx, cy), icon, font=sans_b(34), fill=color, anchor="mm")


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle([6, 6, W - 7, H - 7], outline=INK, width=2)
    d.rectangle([12, 12, W - 13, H - 13], outline=RULE, width=1)

    # ---- Masthead ----
    d.rectangle([12, 12, W - 13, 128], fill=NAVY)
    d.text((W // 2, 52), "THE WORLD TODAY", font=serif_b(62), fill=(255, 255, 255), anchor="mm")
    d.text((W // 2, 104), "SUNDAY  ·  6  DECEMBER  2026", font=sans_b(24), fill=AMBER, anchor="mm")

    # ---- Lead story: Fort Hood execution ----
    d.text((36, 152), "FORT HOOD  ·  TEXAS", font=sans_b(19), fill=(185, 28, 28))
    lead_head = ["U.S. MILITARY EXECUTES", "FORT HOOD GUNMAN"]
    ly = 182
    for line in lead_head:
        d.text((36, ly), line, font=serif_b(38), fill=INK)
        ly += 44
    lead_sum = ("Nidal Hasan, who killed 13 people in the 2009 Fort Hood shooting, "
                "was executed by firing squad on Saturday — the U.S. military's "
                "first execution in 65 years.")
    sy = ly + 8
    for line in wrap(d, lead_sum, sans(19), 620):
        d.text((36, sy), line, font=sans(19), fill=(52, 54, 64))
        sy += 26

    # Lead stat box: 65 years.
    bx0, by0, bx1, by1 = 700, 150, 988, 318
    d.rounded_rectangle([bx0, by0, bx1, by1], radius=8, fill=(226, 236, 246),
                        outline=(180, 196, 214), width=1)
    d.text(((bx0 + bx1) // 2, by0 + 62), "65", font=serif_b(92), fill=NAVY, anchor="mm")
    d.text(((bx0 + bx1) // 2, by0 + 122), "YEARS", font=sans_b(24), fill=NAVY, anchor="mm")
    for i, line in enumerate(wrap(d, "since the last U.S. military execution",
                                   sans(16), bx1 - bx0 - 48)):
        d.text(((bx0 + bx1) // 2, by0 + 150 + i * 21), line, font=sans(16),
               fill=(52, 54, 64), anchor="ma")

    d.line([36, 350, W - 36, 350], fill=RULE, width=2)

    # ---- Six stories ----
    panels = [
        ((185, 28, 28), "FUJIAN  ·  CHINA", "Tunnel truck fire kills 26",
         "A truck tyre caught fire in the Jikeng Tunnel, trapping vehicles "
         "in smoke; 26 people died.", "▲"),
        ((194, 65, 12), "BALOCHISTAN  ·  PAKISTAN", "Mine attack kills eight hostages",
         "Gunmen stormed Barrick's Reko Diq mine and seized hostages; an "
         "Australian and two South Africans were among the dead.", "✹"),
        ((21, 128, 61), "RIYADH  ·  SAUDI ARABIA", "Coalition answers Houthi threat",
         "The Saudi-led coalition launched a response as Yemen's Houthis "
         "threatened strikes on Riyadh.", "◆"),
        ((109, 40, 217), "GAZA", "New storm bears down on Gaza",
         "Earlier storms hit 220,000 Palestinians and damaged 103,000 tents; "
         "another storm is on its way.", "☂"),
        ((30, 90, 180), "TVER  ·  RUSSIA", "Ukraine hits missile-fuel plant",
         "Ukrainian missiles and drones struck the Redkino plant, said to make "
         "fuel for cruise missiles.", "✦"),
        ((51, 65, 85), "STRAIT OF HORMUZ", "F-16 crashes; pilot rescued",
         "A U.S. fighter jet went down near the Strait of Hormuz and its "
         "pilot was rescued, reports say.", "✈"),
    ]
    px0, py0, pw, ph, gap = 36, 366, 464, 172, 20
    for i, (color, kicker, head, summ, icon) in enumerate(panels):
        x = px0 + (i % 2) * (pw + gap)
        y = py0 + (i // 2) * (ph + gap)
        draw_panel(d, x, y, pw, ph, color, kicker, head, summ, icon)

    # ---- Footer strip ----
    fy0 = 934
    d.rectangle([12, fy0, W - 13, H - 13], fill=NAVY)
    d.text((36, fy0 + 16), "ALSO TODAY:", font=sans_b(17), fill=AMBER)
    also = ("China reported to test satellite missile interception  ·  UK spy chief: "
            "600,000 Russian troops killed in Ukraine  ·  New Yorkers march for chef "
            "killed in subway attack")
    ay = fy0 + 40
    for line in wrap(d, also, sans(16), W - 72):
        d.text((36, ay), line, font=sans(16), fill=(255, 255, 255))
        ay += 21
    img.save("entry.png", "JPEG", quality=88)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
