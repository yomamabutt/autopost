"""Shared drawing engine for random-fact reels: canvas, pen, narrator, captions, music, encoding."""
import math, multiprocessing, os, subprocess
import wave as wavmod
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, S = 1080, 1920, 30, 2          # S = supersampling factor


def first_font(*paths):
    """First font file that exists, so reels render on Windows and Linux."""
    return next((p for p in paths if os.path.exists(p)), paths[-1])


FONT_BLACK = first_font("C:/Windows/Fonts/ariblk.ttf",
                        os.path.join(os.path.dirname(os.path.abspath(__file__)), "ArchivoBlack-Regular.ttf"))
FONT_BOLD = first_font("C:/Windows/Fonts/arialbd.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf")
FONT_SYM = first_font("C:/Windows/Fonts/seguisym.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")

INK = (28, 28, 34)
BG = (255, 244, 224)
FLOOR = (232, 210, 176)
CARD = (255, 255, 255)
YELLOW = (255, 214, 10)
RED = (232, 52, 52)
BLUE = (47, 125, 225)
NAVY = (31, 58, 147)
GREEN = (40, 170, 90)
SKIN = (242, 201, 160)
SKY1, SKY2 = (120, 190, 255), (200, 232, 255)

FRIEND_CAP = (255, 140, 130)   # caption highlight while the sidekick talks
CHANNEL = "TINY GENIUS"   # label shown at the top of every video
CARD_BOX = (70, 320, 1010, 1010)
CARD_C = ((CARD_BOX[0] + CARD_BOX[2]) / 2, (CARD_BOX[1] + CARD_BOX[3]) / 2)

_fc = {}


def font(path, size):
    k = (path, max(4, int(size * S)))
    if k not in _fc:
        _fc[k] = ImageFont.truetype(path, k[1])
    return _fc[k]


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease_out_back(x):
    x = clamp(x); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def ease_out(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


class Pen:
    """Draws in 1080x1920 coordinates onto the supersampled canvas, with an optional
    scale transform about (cx, cy) used for pop-in animations."""

    def __init__(self, img, cx=0, cy=0, sc=1.0):
        self.img, self.d, self.cx, self.cy, self.sc = img, ImageDraw.Draw(img), cx, cy, sc

    def scaled(self, cx, cy, sc):
        return Pen(self.img, cx, cy, sc)

    def m(self, x, y):
        return ((self.cx + (x - self.cx) * self.sc) * S, (self.cy + (y - self.cy) * self.sc) * S)

    def L(self, v):
        return max(1, int(round(v * self.sc * S)))

    def box(self, x0, y0, x1, y1):
        a, b = self.m(x0, y0), self.m(x1, y1)
        return [min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])]

    def rect(self, x0, y0, x1, y1, fill=None, outline=None, w=0, r=0):
        self.d.rounded_rectangle(self.box(x0, y0, x1, y1), radius=r * self.sc * S, fill=fill,
                                 outline=outline, width=self.L(w) if w else 0)

    def ellipse(self, cx, cy, rx, ry, fill=None, outline=None, w=0):
        self.d.ellipse(self.box(cx - rx, cy - ry, cx + rx, cy + ry), fill=fill, outline=outline,
                       width=self.L(w) if w else 0)

    def pie(self, cx, cy, rx, ry, a0, a1, fill):
        self.d.pieslice(self.box(cx - rx, cy - ry, cx + rx, cy + ry), a0, a1, fill=fill)

    def arc(self, cx, cy, rx, ry, a0, a1, fill, w):
        self.d.arc(self.box(cx - rx, cy - ry, cx + rx, cy + ry), a0, a1, fill=fill, width=self.L(w))

    def line(self, pts, fill=INK, w=10, caps=True):
        mp = [self.m(*p) for p in pts]
        self.d.line(mp, fill=fill, width=self.L(w), joint="curve")
        if caps:
            r = self.L(w) / 2
            for x, y in (mp[0], mp[-1]):
                self.d.ellipse([x - r, y - r, x + r, y + r], fill=fill)

    def poly(self, pts, fill=None, outline=None, w=0):
        self.d.polygon([self.m(*p) for p in pts], fill=fill, outline=outline, width=self.L(w) if w else 0)

    def text(self, x, y, txt, size, fill=INK, anchor="mm", fp=FONT_BLACK, stroke=0, sfill=INK):
        self.d.text(self.m(x, y), txt, font=font(fp, size * self.sc), fill=fill, anchor=anchor,
                    stroke_width=int(stroke * self.sc * S), stroke_fill=sfill)

    def text_w(self, txt, size, fp=FONT_BLACK):
        b = font(fp, size).getbbox(txt)
        return (b[2] - b[0]) / S

    def arrow(self, x0, y0, x1, y1, fill=RED, w=10, head=26):
        self.line([(x0, y0), (x1, y1)], fill, w)
        a = math.atan2(y1 - y0, x1 - x0)
        p1 = (x1 + head * math.cos(a), y1 + head * math.sin(a))
        p2 = (x1 + head * 0.9 * math.cos(a + 2.4), y1 + head * 0.9 * math.sin(a + 2.4))
        p3 = (x1 + head * 0.9 * math.cos(a - 2.4), y1 + head * 0.9 * math.sin(a - 2.4))
        self.poly([p1, p2, p3], fill=fill)

    def stamp(self, x, y, txt, size, color=RED, angle=-8, alpha=1.0):
        """Rotated outlined text box, pasted onto the canvas."""
        if self.sc < 0.2:
            return
        f = font(FONT_BLACK, size * self.sc)
        b = f.getbbox(txt)
        pad = int(18 * self.sc * S)
        tw, th = b[2] - b[0] + pad * 2, b[3] - b[1] + pad * 2
        im = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([3, 3, tw - 4, th - 4], radius=pad, outline=color + (255,),
                            width=max(2, int(8 * self.sc * S)), fill=(255, 255, 255, 230))
        d.text((tw / 2, th / 2), txt, font=f, fill=color, anchor="mm")
        im = im.rotate(angle, expand=True, resample=Image.BICUBIC)
        if alpha < 1:
            im.putalpha(im.getchannel("A").point(lambda v: int(v * alpha)))
        cx, cy = self.m(x, y)
        self.img.paste(im, (int(cx - im.width / 2), int(cy - im.height / 2)), im)


def sky_window(pen, cx, cy, w, h, r, t, frame=(205, 210, 220)):
    """An airplane window (frame + sky with drifting clouds), clipped to its rounded shape."""
    pen.rect(cx - w / 2 - 26, cy - h / 2 - 26, cx + w / 2 + 26, cy + h / 2 + 26, fill=frame,
             outline=INK, w=6, r=r + 24)
    x0, y0, x1, y1 = [int(v) for v in pen.box(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)]
    iw, ih = max(2, x1 - x0), max(2, y1 - y0)
    sky = Image.new("RGB", (iw, ih))
    grad = np.linspace(0, 1, ih)[:, None, None]
    arr = (np.array(SKY1)[None, None, :] * (1 - grad) + np.array(SKY2)[None, None, :] * grad)
    sky = Image.fromarray(np.repeat(arr, iw, axis=1).astype("uint8"))
    d = ImageDraw.Draw(sky)
    k = iw / (w)  # px per unit
    for i, (bx, by, s) in enumerate([(0.1, 0.25, 1.0), (0.6, 0.55, 0.8), (0.3, 0.8, 1.2)]):
        x = ((bx + t * 0.08 * (1 + i * 0.3)) % 1.4 - 0.2) * iw
        y = by * ih
        for dx, dy, rr in [(-0.6, 0.1, 0.5), (0, -0.15, 0.7), (0.6, 0.1, 0.5)]:
            R = rr * 60 * s * k
            d.ellipse([x + dx * 60 * s * k - R, y + dy * 60 * s * k - R,
                       x + dx * 60 * s * k + R, y + dy * 60 * s * k + R], fill=(255, 255, 255))
    mask = Image.new("L", (iw, ih), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, iw - 1, ih - 1], radius=r * pen.sc * S, fill=255)
    pen.img.paste(sky, (x0, y0), mask)
    pen.rect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, outline=INK, w=6, r=r)


# ---------------------------------------------------------------- narrator ---
def narrator(pen, x, feet, t, talk=0.0, pose="idle", look=(0.6, -0.4), scale=1.0):
    """The account's main character: cap + blue shirt. talk = mouth openness 0..1."""
    p = pen.scaled(x, feet, scale)
    bob = math.sin(t * 2 * math.pi * 1.7) * (7 if talk > 0 else 3)
    hx, hy = x + math.sin(t * 2.1) * 4, feet - 300 + bob
    sy = feet - 215 + bob  # shoulder y
    # legs
    p.line([(x - 22, feet - 120 + bob * 0.5), (x - 38, feet)], INK, 13)
    p.line([(x + 22, feet - 120 + bob * 0.5), (x + 38, feet)], INK, 13)
    p.line([(x - 38, feet), (x - 62, feet)], INK, 13)
    p.line([(x + 38, feet), (x + 62, feet)], INK, 13)
    # arms
    sw = math.sin(t * 5) * 12 * (1 if talk > 0 else 0.3)
    poses = {
        "idle":  [(x - 92, sy + 70 + sw, x - 100, sy + 135 - sw), (x + 92, sy + 70 - sw, x + 105, sy + 130 + sw)],
        "point": [(x - 90, sy + 75 + sw, x - 98, sy + 140), (x + 120, sy - 40, x + 185, sy - 125)],
        "shrug": [(x - 115, sy + 30, x - 150, sy - 35 + sw), (x + 115, sy + 30, x + 150, sy - 35 - sw)],
        "wave":  [(x - 92, sy + 70, x - 100, sy + 135), (x + 120, sy - 50, x + 150 + 30 * math.sin(t * 12), sy - 160)],
    }
    (le, lh), (re, rh) = [(pt[:2], pt[2:]) for pt in poses[pose]]
    p.line([(x - 52, sy), le, lh], INK, 13)
    p.line([(x + 52, sy), re, rh], INK, 13)
    p.ellipse(*lh, 17, 17, fill=SKIN, outline=INK, w=5)
    p.ellipse(*rh, 17, 17, fill=SKIN, outline=INK, w=5)
    # shirt
    p.poly([(x - 58, sy - 8), (x + 58, sy - 8), (x + 48, feet - 112 + bob * 0.5), (x - 48, feet - 112 + bob * 0.5)],
           fill=BLUE, outline=INK, w=6)
    p.line([(x - 52, sy - 4), (x + 52, sy - 4)], INK, 6, caps=False)
    # head
    p.ellipse(hx, hy, 78, 74, fill=SKIN, outline=INK, w=6)
    # cap
    p.pie(hx, hy - 12, 80, 70, 180, 360, NAVY)
    p.arc(hx, hy - 12, 80, 70, 180, 360, INK, 6)
    p.rect(hx + 20, hy - 22, hx + 125, hy - 6, fill=NAVY, outline=INK, w=5, r=8)
    p.line([(hx - 80, hy - 12), (hx + 80, hy - 12)], INK, 6, caps=False)
    # eyes
    blink = (t % 3.3) < 0.12
    for ex in (hx - 26, hx + 28):
        if blink:
            p.line([(ex - 16, hy + 12), (ex + 16, hy + 12)], INK, 6)
        else:
            p.ellipse(ex, hy + 12, 19, 24, fill=(255, 255, 255), outline=INK, w=4)
            p.ellipse(ex + look[0] * 7, hy + 12 + look[1] * 9, 9, 10, fill=INK)
    # mouth
    mx, my = hx + 4, hy + 50
    if talk > 0.08:
        p.ellipse(mx, my, 20, 5 + 13 * talk, fill=(150, 30, 40), outline=INK, w=4)
    else:
        p.arc(mx, my - 10, 20, 12, 20, 160, INK, 5)


def friend(pen, x, feet, t, talk=0.0, scale=1.0):
    """The sidekick: red shirt, messy hair. Asks what the viewer is thinking."""
    p = pen.scaled(x, feet, scale)
    bob = math.sin(t * 2 * math.pi * 1.9 + 1) * (9 if talk > 0 else 3)
    hx, hy, sy = x + math.sin(t * 1.9 + 2) * 4, feet - 285 + bob, feet - 200 + bob
    for sx in (-1, 1):
        p.line([(x + sx * 20, feet - 110 + bob * 0.5), (x + sx * 34, feet)], INK, 13)
        p.line([(x + sx * 34, feet), (x + sx * 58, feet)], INK, 13)
        up = -45 if talk > 0 else 125
        hand = (x + sx * (125 if talk > 0 else 92), sy + up + 10 * math.sin(t * 9 + sx))
        p.line([(x + sx * 48, sy), (x + sx * 100, sy + (30 if talk > 0 else 66)), hand], INK, 13)
        p.ellipse(*hand, 17, 17, fill=SKIN, outline=INK, w=5)
    p.poly([(x - 54, sy - 8), (x + 54, sy - 8), (x + 45, feet - 102 + bob * 0.5), (x - 45, feet - 102 + bob * 0.5)],
           fill=RED, outline=INK, w=6)
    hair = [(hx + 92 * math.cos(math.radians(a)) * (1.16 if k % 2 else 0.95),
             hy + 6 + 88 * math.sin(math.radians(a)) * (1.2 if k % 2 else 0.95)) for k, a in enumerate(range(180, 361, 15))]
    p.poly(hair, fill=(110, 70, 40), outline=INK, w=6)
    p.ellipse(hx, hy + 8, 74, 68, fill=SKIN, outline=INK, w=6)
    p.pie(hx, hy + 6, 74, 66, 195, 345, (110, 70, 40))
    big = 1.18 if talk > 0 else 1.0
    for ex in (hx - 28, hx + 26):
        if (t + 1.4) % 3.7 < 0.12:
            p.line([(ex - 16, hy + 14), (ex + 16, hy + 14)], INK, 6)
        else:
            p.ellipse(ex, hy + 14, 18 * big, 22 * big, fill=(255, 255, 255), outline=INK, w=4)
            p.ellipse(ex - 6, hy + 11, 9, 10, fill=INK)
    if talk > 0.08:
        p.ellipse(hx - 4, hy + 50, 17, 5 + 13 * talk, fill=(150, 30, 40), outline=INK, w=4)
    else:
        p.arc(hx - 4, hy + 40, 18, 11, 20, 160, INK, 5)


# ---------------------------------------------------------------- captions ---
def caption_groups(lines, max_words=3, max_chars=16):
    groups = []
    for ln in lines:
        cur = []
        for w in ln["words"]:
            if cur and (len(cur) >= max_words or len(" ".join(x["w"] for x in cur + [w])) > max_chars):
                groups.append(cur); cur = []
            cur.append(w)
        if cur:
            groups.append(cur)
        if groups:
            groups[-1] = groups[-1]  # last group of the line
            groups[-1][-1]["line_end"] = ln["e"]
        for g in groups:
            g[0].setdefault("who", ln.get("who"))
    out = []
    for i, g in enumerate(groups):
        s = g[0]["s"]
        nxt = groups[i + 1][0]["s"] if i + 1 < len(groups) else g[-1]["e"] + 0.3
        e = min(nxt, g[-1].get("line_end", nxt) + 0.25) if "line_end" in g[-1] else nxt
        out.append({"s": s, "e": e, "words": g, "who": g[0].get("who")})
    return out


def draw_caption(pen, groups, t, y=1110, size=82, shift=0.08):
    t = t + shift
    for g in groups:
        if g["s"] <= t < g["e"]:
            ws = [w["w"].upper() for w in g["words"]]
            pop = 1 + 0.12 * (1 - ease_out((t - g["s"]) / 0.12))
            sz = size * pop
            space = pen.text_w(" ", sz)
            widths = [pen.text_w(w, sz) for w in ws]
            # wrap into max two lines of <= 940px
            rows, row, rw = [], [], 0
            for i, wd in enumerate(widths):
                if row and rw + space + wd > 940:
                    rows.append(row); row, rw = [], 0
                rw += (space if row else 0) + wd; row.append(i)
            rows.append(row)
            for ri, row in enumerate(rows):
                tot = sum(widths[i] for i in row) + space * (len(row) - 1)
                x = 540 - tot / 2
                yy = y + (ri - (len(rows) - 1) / 2) * size * 1.12
                for i in row:
                    w = g["words"][i]
                    nxt_s = g["words"][i + 1]["s"] if i + 1 < len(ws) else g["e"]
                    active = w["s"] <= t < nxt_s
                    pen.text(x, yy, ws[i], sz, fill=(FRIEND_CAP if g["who"] else YELLOW) if active else (255, 255, 255),
                             anchor="lm", stroke=9, sfill=INK)
                    x += widths[i] + space
            return


def mouth_open(lines, t, who=None):
    for ln in lines:
        if ln.get("who") != who:
            continue
        if who and ln["s"] <= t < ln["e"]:               # short lines: keep talking right through
            return 0.35 + 0.65 * abs(math.sin((t - ln["s"]) * 20))
        for w in ln["words"]:
            if w["s"] <= t < w["e"]:
                return 0.45 + 0.55 * abs(math.sin((t - w["s"]) * 22))
    return 0.0


# ---------------------------------------------------------------- music ---
def make_music(path, dur, bpm=100, sr=44100):
    """Original, quiet lo-fi loop: pad chords + plucked arpeggio + soft kick."""
    n = int(dur * sr); t = np.arange(n) / sr
    beat = 60 / bpm
    prog = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]  # Am F C G
    hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    out = np.zeros(n)
    bar = beat * 4
    for i in range(int(dur / bar) + 1):
        ch = prog[i % 4]; s0 = int(i * bar * sr); s1 = min(n, int((i + 1) * bar * sr))
        if s0 >= n: break
        tt = t[s0:s1] - t[s0]
        env = np.minimum(1, tt / 0.4) * np.minimum(1, (bar - tt) / 0.3)
        for m in ch:
            out[s0:s1] += 0.10 * env * np.sin(2 * np.pi * hz(m) * tt)
        for k in range(8):  # arpeggio eighths
            a0 = int((i * bar + k * beat / 2) * sr)
            if a0 >= n: break
            a1 = min(n, a0 + int(0.4 * sr)); ta = t[a0:a1] - t[a0]
            m = ch[[0, 1, 2, 1][k % 4]] + 12
            out[a0:a1] += 0.12 * np.exp(-ta * 9) * np.sin(2 * np.pi * hz(m) * ta)
        for k in (0, 2):  # soft kick
            k0 = int((i * bar + k * beat) * sr)
            if k0 >= n: break
            k1 = min(n, k0 + int(0.25 * sr)); tk = t[k0:k1] - t[k0]
            out[k0:k1] += 0.35 * np.exp(-tk * 18) * np.sin(2 * np.pi * (50 + 60 * np.exp(-tk * 30)) * tk)
    fade = np.minimum(1, np.minimum(t / 0.5, (dur - t) / 1.2))
    out = out * fade
    out = out / (np.abs(out).max() + 1e-9) * 0.8
    with wavmod.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((out * 32767).astype("<i2").tobytes())


# ---------------------------------------------------------------- sound effects ---
def sound(name, sr=44100):
    """Small synthesized effects, so nothing needs a licence."""
    rng = np.random.default_rng(7)
    T = lambda d: np.arange(int(d * sr)) / sr
    sweep = lambda t, f0, f1, d: np.sin(2 * np.pi * (f0 * t + (f1 - f0) * t * t / (2 * d)))
    if name == "whoosh":
        t = T(0.28); n = np.convolve(rng.normal(size=len(t)), np.ones(14) / 14, "same")
        return n * np.sin(np.pi * t / 0.28) ** 2 * 1.6
    if name == "pop":
        t = T(0.09); return sweep(t, 380, 1100, 0.09) * np.exp(-t * 34)
    if name == "ding":
        t = T(0.8); return (np.sin(2 * np.pi * 1318 * t) + 0.5 * np.sin(2 * np.pi * 2637 * t)) * np.exp(-t * 6) * 0.6
    if name == "boing":
        t = T(0.55); return np.sin(2 * np.pi * (170 + 70 * np.sin(2 * np.pi * 9 * t) * np.exp(-t * 4) + 120 * t) * t) * np.exp(-t * 5)
    if name == "buzz":
        t = T(0.38); return np.sign(np.sin(2 * np.pi * 118 * t)) * np.minimum(1, (0.38 - t) / 0.05) * 0.4
    if name == "beep":
        t = T(0.75); return np.sin(2 * np.pi * 980 * t) * ((t * 4) % 1 < 0.5) * 0.45
    if name == "ticks":
        out = np.zeros(int(1.4 * sr)); c = T(0.012); c = rng.normal(size=len(c)) * np.exp(-c * 400)
        for a in np.sort(rng.uniform(0, 1.35, 20)):
            i = int(a * sr); out[i:i + len(c)] += c[:len(out) - i]
        return out * 0.7
    if name == "bubbles":
        out = np.zeros(int(0.9 * sr))
        for k, a in enumerate(np.linspace(0, 0.75, 7)):
            t = T(0.08); f = 300 + 90 * (k * 3 % 5); i = int(a * sr)
            out[i:i + len(t)] += sweep(t, f, f * 1.9, 0.08) * np.exp(-t * 30)
        return out
    if name == "boom":
        t = T(0.9); n = np.convolve(rng.normal(size=len(t)), np.ones(60) / 60, "same") * 5
        return (np.sin(2 * np.pi * (38 * t + 5 * (1 - np.exp(-t * 14)))) + n * 0.6) * np.exp(-t * 5)
    raise ValueError(f"unknown sound effect: {name}")


def make_sfx(path, events, dur, sr=44100):
    """events: [(seconds, name, volume)]"""
    out = np.zeros(int(dur * sr))
    for at, name, vol in events:
        a = sound(name, sr); a = a / (np.abs(a).max() + 1e-9) * vol; i = max(0, int(at * sr)); a = a[:max(0, len(out) - i)]
        out[i:i + len(a)] += a
    with wavmod.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((np.clip(out, -1, 1) * 32767).astype("<i2").tobytes())


# ---------------------------------------------------------------- output ---
def finish(canvas, zoom=1.0, focus=(540, 860)):
    """Downsample the supersampled canvas to 1080x1920, with a slow camera push-in."""
    cw, ch = W / zoom, H / zoom
    fx = clamp(focus[0] - cw / 2, 0, W - cw); fy = clamp(focus[1] - ch / 2, 0, H - ch)
    return canvas.resize((W, H), Image.LANCZOS, box=(fx * S, fy * S, (fx + cw) * S, (fy + ch) * S),
                         reducing_gap=2.0)


ORANGE = (255, 120, 20)
WHITE = (255, 255, 255)
GLASS = (44, 48, 64)


def label(p, txt, y=392, size=50, color=INK):
    p.text(540, y, txt, size, fill=color)


def loop(lt, period):
    return (lt % period) / period


def check(p, x, y, s=50):
    p.line([(x - s, y), (x - s * 0.3, y + s * 0.7), (x + s, y - s * 0.8)], GREEN, 18)


def cross(p, x, y, s=60):
    p.line([(x - s, y - s), (x + s, y + s)], RED, 18)
    p.line([(x + s, y - s), (x - s, y + s)], RED, 18)


def wave(p, x0, x1, y, amp, wl, ph, col, w=8, env=None):
    """Sine wave from x0 to x1. env(f) optionally scales amplitude along the wave (f in 0..1)."""
    n = max(2, int((x1 - x0) / 6))
    pts = []
    for i in range(n + 1):
        f = i / n; x = x0 + (x1 - x0) * f
        a = amp * (env(f) if env else 1)
        pts.append((x, y + a * math.sin(2 * math.pi * (x - x0) / wl - ph)))
    p.line(pts, col, w)


def pop(p, cx, cy, lt, t0, dur=0.3):
    """Scaled pen that pops in at local time t0, or None before then."""
    k = ease_out_back((lt - t0) / dur)
    return p.scaled(cx, cy, k) if k > 0.02 else None


def word_t(line, word):
    """Start time (s, global) of the first word in the line that starts with `word`."""
    for w in line["words"]:
        if w["w"].lower().strip(".,?!'\"").startswith(word.lower().strip(".,?!'\"")):
            return w["s"]
    return line["s"]


def background(p):
    p.rect(0, 0, W, H, fill=BG)
    p.rect(0, 1650, W, H, fill=FLOOR)
    p.line([(0, 1650), (W, 1650)], INK, 6, caps=False)


def brand_chip(p):
    p.rect(330, 215, 750, 285, fill=INK, r=35)
    p.text(540, 251, CHANNEL, 40, fill=YELLOW)


def end_card(p, lt, t, cover, question, talk=0.0):
    """Repeats the topic, so a cover picked from the end still says what the video is about."""
    brand_chip(p)
    q = p.scaled(540, 430, ease_out_back(lt / 0.3))
    q.rect(70, 325, 1010, 545, fill=YELLOW, outline=INK, w=8, r=36)
    for i, (txt, col) in enumerate(zip(cover, (INK, RED))):
        q.text(540, 388 + 96 * i, txt, min(76, 76 * 860 / max(1, p.text_w(txt, 76))), fill=col)
    q = p.scaled(540, 690, ease_out_back((lt - 0.15) / 0.3))
    if q.sc > 0.05:
        q.rect(70, 590, 1010, 800, fill=WHITE, outline=INK, w=7, r=40)
        q.poly([(300, 797), (380, 797), (315, 860)], fill=WHITE, outline=INK, w=7); q.rect(296, 775, 386, 797, fill=WHITE)
        for i, txt in enumerate(question):
            q.text(540, 655 + 82 * i, txt, min(62, 62 * 860 / max(1, p.text_w(txt, 62))), fill=BLUE)
    pul = 1 + 0.05 * math.sin(lt * 8)
    b = p.scaled(540, 960, pul * ease_out_back((lt - 0.4) / 0.3))
    if b.sc > 0.05:
        b.rect(130, 895, 950, 1025, fill=RED, outline=INK, w=8, r=65)
        b.text(540, 960, "FOLLOW FOR MORE", 62, fill=WHITE)
    narrator(p, 300, 1640, t, talk, "wave", (0, 0.2), scale=1.22)
    friend(p, 800, 1640, t, 0, 1.12)


_frame = None      # set by run_reel before the worker pool forks


def _frame_bytes(i):
    return _frame(i / FPS).tobytes()


def plan_scenes(lines, total):
    """Merge neighbouring lines that share a scene, and pick the camera cuts inside each one."""
    out = []
    for i, ln in enumerate(lines):
        start = ln["s"] - 0.1 if i else 0.0
        if out and out[-1]["scene"] == ln["scene"]:
            out[-1]["e"] = ln["e"]; out[-1]["words"] = out[-1]["words"] + ln["words"]; out[-1]["cuts"].append(start)
        else:
            out.append({**ln, "start": start, "cuts": []})
    for i, sc in enumerate(out):
        end = out[i + 1]["start"] if i + 1 < len(out) else total
        sc["dur"] = end - sc["start"]
        marks = [sc["start"]] + sc["cuts"] + [end]
        for a, b in zip(marks, marks[1:]):              # nothing holds still for more than ~3 s
            if b - a > 3.0:
                near = min((w["s"] for w in sc["words"] if a + 1.2 < w["s"] < b - 1.0),
                           key=lambda x: abs(x - (a + b) / 2), default=None)
                if near:
                    sc["cuts"].append(near)
        sc["cuts"].sort()
    return out


def run_reel(here, scenes, out_name, argv, end_len=1.2, caption_skip=("hook",)):
    """Render a reel. scenes: {scene_key: (draw_fn(p, lt, t, line), narrator_pose)}.
    draw_fn draws inside the card; line has s, e, dur, words. argv may contain --stills t1,t2,...
    script.json also gives "cover" and "question" (two short lines each) for the end screen, and the
    last line uses the scene "ask", which is spoken over it."""
    import json, sys
    from pathlib import Path
    here = Path(here); build = here / "build"
    script = json.loads((here / "script.json").read_text(encoding="utf-8-sig"))
    tim = json.loads((build / "timings.json").read_text())
    lines = tim["lines"]
    total = tim["total"] + end_len
    plan = plan_scenes(lines, total)
    groups = caption_groups([l for l in lines if l["scene"] != "ask" and (l["scene"] not in caption_skip or l.get("who"))])

    def frame(t):
        canvas = Image.new("RGB", (W * S, H * S), BG)
        p = Pen(canvas)
        background(p)
        ln = plan[0]
        for l in plan:
            if t >= l["start"]:
                ln = l
        lt = t - ln["start"]
        talk = mouth_open(lines, t)
        if ln["scene"] == "ask":
            end_card(p, lt, t, script["cover"], script["question"], talk)
            return finish(canvas, 1.0)
        brand_chip(p)
        fn, pose = scenes[ln["scene"]]
        x0, y0, x1, y1 = CARD_BOX
        p.rect(x0 + 12, y0 + 14, x1 + 12, y1 + 14, fill=INK, r=40)
        p.rect(x0, y0, x1, y1, fill=CARD, outline=INK, w=7, r=40)
        k = 0.82 + 0.18 * ease_out_back(lt / 0.32)
        fn(p.scaled(*CARD_C, k), lt, t, ln)
        look = (0.7, -0.7) if pose == "point" else (0.2, 0.1)
        ftalk = mouth_open(lines, t, "friend")
        narrator(p, 300, 1640, t, talk, pose, (0.9, 0.1) if ftalk else look, scale=1.22)
        friend(p, 800, 1640, t, ftalk, 1.12)
        draw_caption(p, groups, t, y=1082, size=76)
        done = [c for c in ln["cuts"] if t >= c]
        since = t - (done[-1] if done else ln["start"])
        return finish(canvas, (1.09 if len(done) % 2 else 1.0) + 0.03 * clamp(since / 3.0), (540, 900))

    if "--stills" in argv:
        ts = [float(x) for x in argv[argv.index("--stills") + 1].split(",")]
        for i, tt in enumerate(ts):
            frame(tt).save(build / f"still_{i:02d}.png")
        print("stills:", len(ts))
        return
    make_music(build / "music.wav", total)
    events = [(sc["start"] - 0.06, "whoosh", 0.16) for sc in plan[1:]] + [(c - 0.02, "pop", 0.10) for sc in plan for c in sc["cuts"]]
    for src, ln in zip(script["lines"], lines):
        for name, at in src.get("sfx", []):              # at: a word in the line, or seconds into it
            events.append((word_t(ln, at) if isinstance(at, str) else ln["s"] + at, name, 0.34))
    make_sfx(build / "sfx.wav", events, total)
    out = here.parent / out_name
    enc = encoder(out, build / "voice.wav", build / "music.wav", build / "sfx.wav")
    n = int(total * FPS)
    global _frame
    _frame = frame
    pool = None
    if "fork" in multiprocessing.get_all_start_methods():   # not on Windows
        pool = multiprocessing.get_context("fork").Pool(os.cpu_count())
    for i, data in enumerate(pool.imap(_frame_bytes, range(n), 4) if pool else map(_frame_bytes, range(n))):
        enc.stdin.write(data)
        if i % 300 == 0:
            print(f"frame {i}/{n}", flush=True)
    if pool:
        pool.close(); pool.join()
    enc.stdin.close(); enc.wait()
    print("done:", out, f"{total:.2f}s")


def encoder(out, voice, music, sfx, music_vol=0.10):
    return subprocess.Popen([
        "ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
        "-r", str(FPS), "-i", "-", "-i", str(voice), "-i", str(music), "-i", str(sfx), "-filter_complex",
        f"[1:a]apad[v];[2:a]volume={music_vol}[m];[v][m][3:a]amix=inputs=3:duration=shortest:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100[a]",
        "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
        "-shortest", str(out)], stdin=subprocess.PIPE)
