import sys; sys.path.insert(0, "/home/claude/work/art3")
import pro
from lib import *
# Overtime: after the Oberheim OB series panel. Black faceplate, white legends, an orange tab for each section,
# black knobs with a white pointer line and a printed 0-10 scale, small amber-lit square buttons, walnut cheeks.
NAME = "Overtime"
STYLE = dict(background="ff0b0b0d", accent="ffe6221c", text="fff2efe6", muted="ffa8a49a")
NAME_RGB, VAL_RGB = (242, 239, 230), (168, 164, 154)
ORG, ORG2 = (238, 122, 28), (255, 168, 72)
RED, RED2 = (230, 34, 28), (255, 96, 80)   # OB-Xa LEDs
PANEL = (14, 14, 16); WHITE = (242, 239, 230)
def knob(bipolar=False):
    def static(n):
        c = n / 2; im = Image.new("RGBA", (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        f = font(pro.EXO, 9 * S)
        for k in range(11):
            a = math.radians(-135 + 270 * k / 10); r0, r1 = 56 * S, (64 if k % 5 == 0 else 61) * S
            d.line((c + r0 * math.sin(a), c - r0 * math.cos(a), c + r1 * math.sin(a), c - r1 * math.cos(a)), fill=WHITE + (255,), width=int(1.3 * S))
        for k, tx in ((0, "0"), (5, "5"), (10, "10")):
            a = math.radians(-135 + 270 * k / 10); rr = 50 * S
            if k in (0, 10): d.text((c + rr * math.sin(a), c - rr * math.cos(a) + 1 * S), tx, font=f, fill=(200, 196, 186, 255), anchor="mm")
        # skirted black knob with a knurled rim
        d.ellipse((c - 42 * S, c - 42 * S, c + 42 * S, c + 42 * S), fill=(6, 6, 7, 255), outline=(70, 70, 74, 255), width=int(1.2 * S))
        for k in range(60):
            a = math.radians(k * 6); r0, r1 = 38.5 * S, 41.5 * S
            d.line((c + r0 * math.sin(a), c - r0 * math.cos(a), c + r1 * math.sin(a), c - r1 * math.cos(a)), fill=(46, 46, 50, 255), width=int(1.0 * S))
        cap = Image.new("RGBA", (n, n), (0, 0, 0, 0)); cd = ImageDraw.Draw(cap)
        for i in range(34, 0, -1):
            t = 1 - i / 34; col = lerp((20, 20, 22), (58, 58, 62), t)
            cd.ellipse((c - i * S, c - i * S - (34 - i) * 0.22 * S, c + i * S, c + i * S - (34 - i) * 0.22 * S), fill=tuple(int(q) for q in col) + (255,))
        cd.ellipse((c - 34 * S, c - 34 * S, c + 34 * S, c + 34 * S), outline=(84, 84, 90, 255), width=int(1.0 * S))
        im.alpha_composite(cap)
        sp = Image.new("RGBA", (n, n), (0, 0, 0, 0)); ImageDraw.Draw(sp).ellipse((c - 20 * S, c - 29 * S, c + 6 * S, c - 15 * S), fill=(255, 255, 255, 38))
        im.alpha_composite(sp.filter(ImageFilter.GaussianBlur(5 * S)))
        return im
    def dyn(im, n, v):
        c = n / 2; a = -135 + 270 * v; d = ImageDraw.Draw(im); R = 52 * S
        lo, hi = (min(0, a), max(0, a)) if bipolar else (-135, a)
        pass
        ar = math.radians(a); p0, p1 = 6 * S, 34 * S
        d.line((c + p0 * math.sin(ar), c - p0 * math.cos(ar), c + p1 * math.sin(ar), c - p1 * math.cos(ar)), fill=WHITE + (255,), width=int(3.4 * S))
    return knob_frames(static, dyn)
def fader(): return pro.fader_strip_v()
def _key(w, h, on, label, ledy):
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(out)
    kw, kh = min(w - 8, 64), h - ledy - 8
    pad = rrect_grad(kw, kh, (150, 148, 142) if not on else (166, 164, 158), (84, 82, 78) if not on else (96, 94, 90), 2, outline=(18, 18, 18), ow=1.4, hl=40)
    out.alpha_composite(pad, ((w - kw) // 2, ledy + 8))
    cx, cy = w / 2, ledy / 2 + 2
    d.ellipse((cx - 7, cy - 7, cx + 7, cy + 7), fill=(10, 10, 10, 255), outline=(190, 188, 180, 255), width=2)   # LED bezel
    d.ellipse((cx - 4, cy - 4, cx + 4, cy + 4), fill=(RED2 if on else (74, 16, 14)) + (255,))
    if on:
        glow = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ImageDraw.Draw(glow).ellipse((cx - 11, cy - 11, cx + 11, cy + 11), fill=RED + (120,))
        out.alpha_composite(glow.filter(ImageFilter.GaussianBlur(4)))
    if label:
        f = font(pro.EXO, 12); d.text((w / 2, ledy + 8 + kh / 2), label, font=f, fill=(20, 20, 20, 255), anchor="mm")
    return out
def button(state): return _key(pro.BTN_W, pro.BTN_H, state == "on", "", 22)
def seg(state, label):
    on = state == "on"; w, h = pro.SEG_W, pro.SEG_H
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    key = rrect_grad(w - 22, h - 4, (156, 154, 148) if on else (130, 128, 122), (88, 86, 82) if on else (66, 64, 60), 2, outline=(16, 16, 16), ow=1.4, hl=34)
    im.alpha_composite(key, (22, 2))
    d.ellipse((4, h / 2 - 6, 16, h / 2 + 6), fill=(8, 8, 8, 255), outline=(190, 188, 180, 255), width=2)
    d.ellipse((7, h / 2 - 3, 13, h / 2 + 3), fill=(RED2 if on else (70, 16, 14)) + (255,))
    f = font(pro.EXO, 13); d.text((22 + (w - 22) / 2, h / 2 + 0.5), label, font=f, fill=(18, 18, 18, 255), anchor="mm")
    return im
def bg(titles, used, kinds):
    bgi = vgrad(W, H, (16, 16, 18), (8, 8, 10)); d = ImageDraw.Draw(bgi)
    for r in range(4):
        if not used[r]: continue
        px, py, pw, ph = pro.panel_rect(r)
        # OB-Xa style: plain black field, section title centred between two ruled lines, thin rule along the bottom
        d.rectangle((px, py + 8, px + pw, py + ph), fill=PANEL + (255,))
        t = text_img(titles[r], pro.EXO, 12, WHITE, 0.3)
        cx = px + pw // 2; tw = t.width
        for yy in (py + 12, py + 16):
            d.line((px + 8, yy, cx - tw // 2 - 12, yy), fill=(214, 210, 200, 255), width=1)
            d.line((cx + tw // 2 + 12, yy, px + pw - 8, yy), fill=(214, 210, 200, 255), width=1)
        paste(bgi, t, cx - tw // 2, py + 14 - t.height // 2 + 1)
        for yy in (py + ph - 8, py + ph - 5): d.line((px + 8, yy, px + pw - 8, yy), fill=(90, 88, 84, 255), width=1)
    WW = 44
    L = wood(WW, H, 5, (44, 24, 10), (132, 80, 38), contrast=1.15); R = wood(WW, H, 13, (44, 24, 10), (132, 80, 38), flip=True, contrast=1.15)
    paste(bgi, L, 0, 0); paste(bgi, R, W - WW, 0); d = ImageDraw.Draw(bgi)
    for xx in (WW, W - WW - 2): d.rectangle((xx, 0, xx + 1, H), fill=(4, 4, 5, 255))
    for xx in (WW + 2, W - WW - 4): d.rectangle((xx, 0, xx + 1, H), fill=(196, 192, 182, 255))
    side_badge(bgi, "OVERTIME", pro.EXO, WHITE, RED2, (8, 8, 10), RED, 13, 0.24)
    small_logo(bgi, used, WHITE, 11, (14, 14, 16))
    return bgi
