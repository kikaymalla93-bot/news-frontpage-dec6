#!/usr/bin/env python3
"""Render the front page for Sunday 6 December 2026.

Draws one 1024x1024 PNG newspaper page with PIL only (no network).
Every story was reported on 6 December 2026; each card names its
source and that date. Run: python3 render_image.py -> entry.png
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (20, 20, 20)
RED = (178, 34, 34)
GREY = (90, 86, 78)
RULE = (60, 55, 48)
CARD = (255, 253, 247)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap to a pixel width."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(draw, x, y, text, fnt, max_w, leading, fill=INK):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def scene_mine(d, x, y, w, h):
    """Desert mine at dusk: sun, ridges, mine buildings, truck."""
    d.rectangle([x, y, x + w, y + h], fill=(233, 196, 138))
    d.ellipse([x + w - 78, y + 12, x + w - 18, y + 72], fill=(214, 122, 48))
    d.polygon([(x, y + h * 0.55), (x + w * 0.45, y + h * 0.30),
               (x + w, y + h * 0.58), (x + w, y + h), (x, y + h)],
              fill=(188, 138, 82))
    d.polygon([(x, y + h * 0.72), (x + w * 0.55, y + h * 0.52),
               (x + w, y + h * 0.75), (x + w, y + h), (x, y + h)],
              fill=(150, 104, 58))
    # mine headframe
    bx, by = x + 28, y + h - 108
    d.rectangle([bx, by, bx + 86, by + 78], fill=(96, 74, 52))
    d.polygon([(bx + 8, by), (bx + 34, by - 42), (bx + 60, by)],
              fill=(70, 52, 36))
    d.rectangle([bx + 26, by + 30, bx + 60, by + 78], fill=(52, 38, 26))
    # truck
    tx, ty = x + w - 118, y + h - 46
    d.rectangle([tx, ty, tx + 88, ty + 26], fill=(120, 40, 36))
    d.rectangle([tx + 62, ty - 16, tx + 88, ty], fill=(120, 40, 36))
    d.ellipse([tx + 8, ty + 22, tx + 28, ty + 42], fill=(30, 30, 30))
    d.ellipse([tx + 58, ty + 22, tx + 78, ty + 42], fill=(30, 30, 30))


def scene_tunnel(d, x, y, w, h):
    """Expressway tunnel mouth with fire glow."""
    d.rectangle([x, y, x + w, y + h], fill=(58, 62, 70))
    d.polygon([(x, y + h), (x + w * 0.22, y), (x + w * 0.78, y),
               (x + w, y + h)], fill=(32, 33, 38))
    d.ellipse([x + w * 0.36, y + h * 0.42, x + w * 0.64, y + h * 0.95],
              fill=(232, 120, 30))
    d.ellipse([x + w * 0.43, y + h * 0.55, x + w * 0.57, y + h * 0.95],
              fill=(245, 196, 66))
    d.rectangle([x, y + h - 10, x + w, y + h], fill=(90, 90, 88))


def scene_riyadh(d, x, y, w, h):
    """Riyadh skyline at night with tower and warning glow."""
    d.rectangle([x, y, x + w, y + h], fill=(24, 34, 58))
    for i in range(14):
        sx = x + 12 + i * 30
        sy = y + 8 + (i * 37) % 22
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
    d.rectangle([x + 18, y + h - 58, x + 62, y + h], fill=(58, 72, 104))
    d.rectangle([x + 74, y + h - 84, x + 128, y + h], fill=(72, 88, 122))
    d.polygon([(x + 140, y + h), (x + 140, y + 10), (x + 168, y + 2),
               (x + 196, y + 10), (x + 196, y + h)], fill=(96, 114, 148))
    d.rectangle([x + 208, y + h - 48, x + 248, y + h], fill=(58, 72, 104))
    d.rectangle([x + 258, y + h - 66, x + 296, y + h], fill=(72, 88, 122))
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(16, 22, 38))


def scene_ukraine(d, x, y, w, h):
    """Winter front line: snow ground, broken buildings, grey sky."""
    d.rectangle([x, y, x + w, y + h], fill=(168, 178, 188))
    d.rectangle([x, y + h - 34, x + w, y + h], fill=(232, 236, 240))
    d.rectangle([x + 22, y + h - 78, x + 92, y + h - 34], fill=(96, 90, 84))
    d.polygon([(x + 22, y + h - 78), (x + 57, y + h - 104),
               (x + 92, y + h - 78)], fill=(70, 66, 62))
    d.rectangle([x + 118, y + h - 62, x + 168, y + h - 34], fill=(120, 114, 106))
    d.rectangle([x + 196, y + h - 88, x + 262, y + h - 34], fill=(84, 80, 76))
    d.rectangle([x + 196, y + h - 88, x + 228, y + h - 62], fill=(168, 178, 188))
    for i in range(10):
        sx = x + 20 + i * 28
        sy = y + 10 + (i * 53) % 30
        d.ellipse([sx, sy, sx + 5, sy + 5], fill=(255, 255, 255))


def scene_gaza(d, x, y, w, h):
    """Rain over tent camp: grey sky, rain lines, tents."""
    d.rectangle([x, y, x + w, y + h], fill=(126, 138, 150))
    for i in range(12):
        rx = x + 14 + i * 25
        d.line([(rx, y + 8), (rx - 8, y + 34)], fill=(210, 220, 230), width=2)
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(150, 128, 96))
    for i, tx in enumerate((26, 118, 210)):
        d.polygon([(x + tx, y + h - 30), (x + tx + 34, y + h - 66),
                   (x + tx + 68, y + h - 30)], fill=(238, 232, 214))
        d.line([(x + tx + 34, y + h - 66), (x + tx + 34, y + h - 30)],
               fill=(120, 110, 96), width=2)


SCENES = {
    "mine": scene_mine,
    "tunnel": scene_tunnel,
    "riyadh": scene_riyadh,
    "ukraine": scene_ukraine,
    "gaza": scene_gaza,
}


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 28  # margin

    # ---------- masthead ----------
    f_title = font(SERIF, 66)
    f_date = font(SANS_B, 18)
    title = "THE SUNDAY WORLD"
    tw = d.textlength(title, font=f_title)
    d.text(((W - tw) / 2, 18), title, font=f_title, fill=INK)
    d.line([(m, 100), (W - m, 100)], fill=RULE, width=3)
    dateline = "SUNDAY 6 DECEMBER 2026  •  ALL STORIES REPORTED TODAY (UTC)"
    dw = d.textlength(dateline, font=f_date)
    d.text(((W - dw) / 2, 110), dateline, font=f_date, fill=RED)

    # ---------- lead story: Pakistan mine attack ----------
    lx, ly, lw, lh = m, 146, W - 2 * m, 312
    d.rectangle([lx, ly, lx + lw, ly + lh], fill=CARD, outline=RULE, width=2)
    d.rectangle([lx, ly, lx + lw, ly + 34], fill=RED)
    f_kick = font(SANS_B, 19)
    d.text((lx + 14, ly + 6), "LEAD STORY  •  PAKISTAN", font=f_kick,
           fill=(255, 255, 255))
    # scene on the right
    sx, sy, sw, sh = lx + lw - 330, ly + 34, 330, lh - 34
    scene_mine(d, sx, sy, sw, sh)
    d.line([(sx, ly + 34), (sx, ly + lh)], fill=RULE, width=2)
    tx = lx + 16
    tw_text = lw - 330 - 32
    y = ly + 48
    f_head = font(SERIF, 40)
    y = draw_text_block(d, tx, y, "Eight hostages killed in Pakistan mine attack",
                        f_head, tw_text, 46)
    y += 6
    f_body = font(SANS, 19)
    y = draw_text_block(
        d, tx, y,
        "Gunmen stormed Barrick's Reko Diq copper-gold mine in Balochistan "
        "and took about 30 workers hostage. Pakistan said all seven attackers "
        "were killed. The dead include one Australian, two South Africans and "
        "five Pakistanis; the Balochistan Liberation Front claimed the attack.",
        f_body, tw_text, 25)
    f_src = font(SANS_B, 15)
    d.text((tx, ly + lh - 28), "Source: Associated Press — 6 December 2026",
           font=f_src, fill=RED)

    # ---------- four smaller stories ----------
    cards = [
        ("CHINA", "tunnel", "26 killed in China tunnel fire",
         "A truck caught fire in the Jikeng Tunnel in Ningde, Fujian, killing "
         "26 people. The driver has been taken into custody.",
         "Source: China Daily / Xinhua — 6 December 2026"),
        ("MIDDLE EAST", "riyadh", "Saudi coalition hits back as Houthis threaten Riyadh",
         "The Saudi-led coalition hit back after a Houthi missile struck a Red "
         "Sea pier. The Houthis threatened Riyadh's Al Faisaliah Tower and "
         "Aramco office.",
         "Source: Reuters — 6 December 2026"),
        ("UKRAINE", "ukraine", "600,000 Russian troops killed, says MI6 chief",
         "MI6 chief Blaise Metreweli said over 600,000 Russian troops have been "
         "killed in Ukraine, with 1.6 million casualties in all, at the Doha Forum.",
         "Source: CNN — 6 December 2026"),
        ("GAZA", "gaza", "Rain floods Gaza tent camps",
         "Heavy rain flooded camps housing about 1.4 million displaced "
         "Palestinians, as aid groups warned of cold and disease and of limits "
         "on shelter materials.",
         "Source: Vocemundi — 6 December 2026"),
    ]
    cw = (W - 2 * m - 16) // 2
    ch = 258
    gy = 460
    f_ck = font(SANS_B, 15)
    f_ch = font(SERIF, 24)
    f_cb = font(SANS, 16)
    f_cs = font(SANS_B, 13)
    for i, (kicker, scene, head, body, src) in enumerate(cards):
        cx = m + (i % 2) * (cw + 16)
        cy = gy + (i // 2) * (ch + 12)
        d.rectangle([cx, cy, cx + cw, cy + ch], fill=CARD, outline=RULE, width=2)
        SCENES[scene](d, cx + 2, cy + 2, cw - 4, 74)
        d.text((cx + 12, cy + 84), kicker, font=f_ck, fill=RED)
        y = draw_text_block(d, cx + 12, cy + 106, head, f_ch, cw - 24, 28)
        draw_text_block(d, cx + 12, y + 4, body, f_cb, cw - 24, 21)
        d.text((cx + 12, cy + ch - 22), src, font=f_cs, fill=RED)

    # ---------- footer ----------
    d.line([(m, 996), (W - m, 996)], fill=RULE, width=2)
    f_ft = font(SANS, 14)
    foot = "All five stories as reported on 6 December 2026 (UTC). Each story names its source above."
    fw = d.textlength(foot, font=f_ft)
    d.text(((W - fw) / 2, 1002), foot, font=f_ft, fill=GREY)
    return img


def main():
    img = build()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print(out, img.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
