"""Render "Your banana is radioactive". Usage: python render.py [--stills t1,t2,..]"""
import math, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "tools"))
from engine import *  # noqa

GREY = (110, 110, 120)
DARK = (58, 60, 72)

PEEL, PEEL_D = (255, 220, 60), (215, 170, 30)
GLOW = (170, 240, 90)


def banana(p, cx, cy, s=1.0, mood="happy", ang=0.0, glow=0.0, t=0.0):
    c, n = math.cos(ang), math.sin(ang)
    R = lambda a, b: (cx + (a * c - b * n) * s, cy + (a * n + b * c) * s)
    lo, hi = [], []
    for k in range(25):
        a = math.radians(20 + 140 * k / 24); th = 58 * math.sin(math.pi * k / 24) ** 0.6 + 8
        lo.append((math.cos(a) * (170 + th / 2), -95 + math.sin(a) * (150 + th / 2)))
        hi.append((math.cos(a) * (170 - th / 2), -95 + math.sin(a) * (150 - th / 2)))
    if glow:
        g = 26 + 10 * math.sin(t * 6)
        p.line([R(*q) for q in [((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) for a, b in zip(lo, hi)]], GLOW, (75 + g) * s)
    p.poly([R(*q) for q in lo + hi[::-1]], fill=PEEL, outline=INK, w=7)
    for q in (lo[0], lo[-1]):
        p.ellipse(*R(q[0], q[1] - 6), 15 * s, 15 * s, fill=(110, 80, 40), outline=INK, w=4)
    for sx in (-1, 1):
        x, y = R(sx * 28, 44)
        if mood == "cool":
            p.rect(x - 27 * s, y - 14 * s, x + 27 * s, y + 13 * s, fill=INK, r=8 * s)
        else:
            p.ellipse(x, y, 11 * s, 14 * s, fill=INK)
    if mood == "cool":
        p.line([R(-28, 38), R(28, 38)], INK, 8)
    m = R(0, 66)
    if mood == "sad":
        p.arc(m[0], m[1] + 10 * s, 16 * s, 11 * s, 200, 340, INK, 5)
    else:
        p.arc(m[0], m[1] - 5 * s, 18 * s, 12 * s, 20, 160, INK, 5)


def trefoil(p, x, y, r):
    p.ellipse(x, y, r, r, fill=YELLOW, outline=INK, w=7)
    for k in range(3):
        p.pie(x, y, r * 0.8, r * 0.8, -30 + 120 * k + 90 + 30 - 60, -30 + 120 * k + 90 + 30, INK)
    p.ellipse(x, y, r * 0.26, r * 0.26, fill=YELLOW); p.ellipse(x, y, r * 0.16, r * 0.16, fill=INK)


def atom(p, x, y, r, txt, col=(200, 160, 240), face=None):
    p.ellipse(x, y, r, r, fill=col, outline=INK, w=6)
    p.text(x, y - (r * 0.25 if face else 0), txt, min(r * 0.62, r * 2.2 / len(txt)))
    if face:
        for sx in (-1, 1):
            p.ellipse(x + sx * r * 0.3, y + r * 0.2, r * 0.09, r * 0.12, fill=INK)
        p.arc(x, y + r * 0.42, r * 0.28, r * 0.2, 20, 160, INK, 5)


def person(p, x, y, s, col, arms):
    p.ellipse(x, y - 210 * s, 62 * s, 62 * s, fill=SKIN, outline=INK, w=6)
    for sx in (-1, 1):
        p.line([(x + sx * 20 * s, y), (x + sx * 28 * s, y + 90 * s)], INK, 12)
        p.ellipse(x + sx * 22 * s, y - 215 * s, 8 * s, 10 * s, fill=INK)
    p.arc(x, y - 195 * s, 24 * s, 17 * s, 20, 160, INK, 5)
    p.rect(x - 52 * s, y - 145 * s, x + 52 * s, y + 10 * s, fill=col, outline=INK, w=6, r=18 * s)
    for ax, ay in arms:
        sx = 1 if ax > 0 else -1
        p.line([(x + sx * 48 * s, y - 120 * s), (x + ax * s, y + ay * s)], INK, 12)


# ----------------------------------------------------------------- scenes ---
def sc_hook(p, lt, t, ln):
    p.rect(110, 360, 970, 540, fill=YELLOW, outline=INK, w=6, r=28)
    p.text(540, 415, "WHY IS YOUR BANANA", 58); p.text(540, 495, "RADIOACTIVE?", 72, fill=RED)
    banana(p, 540, 800, 1.55, glow=1, t=t)


def sc_potassium(p, lt, t, ln):
    label(p, "PACKED WITH POTASSIUM", size=52, color=BLUE)
    banana(p, 540, 750, 1.6)
    for k in range(6):
        q = pop(p, 200 + k * 136, 530 + (k % 2) * 60, lt, 0.4 + k * 0.18)
        if q:
            atom(q, 200 + k * 136, 520 + (k % 2) * 60, 44, "K")


def sc_weirdo(p, lt, t, ln):
    label(p, "ABOUT 1 IN 10,000", size=58, color=BLUE)
    for r in range(4):
        for c in range(7):
            if (r, c) not in ((1, 3), (2, 3), (1, 4), (2, 4), (1, 2), (2, 2)):
                atom(p, 180 + c * 120, 500 + r * 130, 40, "K")
    q = pop(p, 540, 695, lt, word_t(ln, "weirdo") - ln["s"] - 0.1)
    if q:
        w = 6 * math.sin(lt * 14)
        atom(q, 540 + w, 695, 125, "K-40", GLOW, True)


def sc_unstable(p, lt, t, ln):
    t0 = word_t(ln, "falls") - ln["s"]; label(p, "UNSTABLE", size=68, color=RED)
    if lt < t0:
        atom(p, 540 + 9 * math.sin(lt * 40), 700, 150, "K-40", GLOW, True)
    else:
        f = ease_out((lt - t0) / 0.6)
        atom(p, 540 - 60 * f, 710, 125, "UH OH", GLOW, True)
        for k in range(3):
            u = loop(lt - t0 + k * 0.4, 1.2); wave(p, 640, 700 + 220 * u, 600 + k * 100, 16, 60, lt * 14, RED, 8)


def sc_clicks(p, lt, t, ln):
    label(p, "15 TIMES A SECOND", size=60, color=RED)
    banana(p, 390, 800, 1.2, glow=1, t=t)
    p.rect(650, 520, 930, 900, fill=(210, 215, 225), outline=INK, w=8, r=28)
    p.pie(790, 700, 110, 110, 180, 360, WHITE); p.arc(790, 700, 110, 110, 180, 360, INK, 6)
    a = math.radians(-125 + 28 * math.sin(lt * 23) * math.sin(lt * 7))
    p.line([(790, 700), (790 + 95 * math.cos(a), 700 + 95 * math.sin(a))], RED, 8)
    p.text(790, 760, "GEIGER", 38); on = (lt * 15) % 1 < 0.5
    p.ellipse(790, 835, 28, 28, fill=RED if on else (110, 30, 30), outline=INK, w=6)
    p.text(330 + (int(lt * 7) % 3) * 70, 560 + (int(lt * 7) % 2) * 50, "tick", 52, fill=GREY, fp=FONT_BOLD)


def sc_slow(p, lt, t, ln):
    label(p, "VERY, VERY PATIENT", size=56, color=BLUE)
    p.ellipse(540, 690, 185, 185, fill=WHITE, outline=INK, w=9)
    for k in range(12):
        a = k * math.pi / 6; p.line([(540 + 150 * math.cos(a), 690 + 150 * math.sin(a)), (540 + 168 * math.cos(a), 690 + 168 * math.sin(a))], INK, 7)
    for sp, L, w in ((9, 130, 9), (0.8, 85, 13)):
        p.line([(540, 690), (540 + L * math.sin(lt * sp), 690 - L * math.cos(lt * sp))], INK, w)
    p.text(540, 935, "HALF GONE IN 1.25 BILLION YEARS", 38, fill=RED)


def sc_port(p, lt, t, ln):
    on = (lt * 3) % 1 < 0.5; label(p, "BEEP BEEP BEEP" if lt > 2 else "BANANA TRUCK", size=58, color=RED if lt > 2 else BLUE)
    x = 180 + 300 * ease_out(clamp(lt / 2.4))
    p.rect(x - 90, 600, x + 230, 830, fill=GREEN, outline=INK, w=8, r=12); banana(p, x + 70, 712, 0.75)
    p.poly([(x + 236, 680), (x + 310, 680), (x + 355, 750), (x + 355, 830), (x + 236, 830)], fill=RED, outline=INK, w=8)
    for wx in (x - 20, x + 130, x + 295):
        p.ellipse(wx, 845, 38, 38, fill=DARK, outline=INK, w=7); p.ellipse(wx, 845, 13, 13, fill=WHITE)
    p.line([(100, 886), (980, 886)], INK, 8)
    p.rect(880, 540, 925, 884, fill=(200, 205, 215), outline=INK, w=7, r=8)
    p.ellipse(902, 515, 40, 40, fill=RED if (on and lt > 2) else (120, 40, 40), outline=INK, w=7)


def sc_guard(p, lt, t, ln):
    label(p, "YOU'RE UNDER ARREST", size=54, color=RED)
    for k in range(9):                              # line-up wall
        p.line([(100, 480 + k * 55), (980, 480 + k * 55)], (225, 225, 232), 5, caps=False)
    banana(p, 540, 690, 1.35, "sad")
    p.rect(395, 830, 685, 960, fill=INK, r=12); p.text(540, 868, "INMATE K-40", 38, fill=WHITE); p.text(540, 922, "TOO A-PEELING", 32, fill=YELLOW)


def sc_flight(p, lt, t, ln):
    label(p, "ONE FLIGHT = 400 BANANAS", size=47, color=BLUE)
    x = 540 + 14 * math.sin(lt * 2); y = 570
    p.poly([(x - 170, y - 20), (x - 215, y - 90), (x - 165, y - 90), (x - 105, y - 35)], fill=BLUE, outline=INK, w=6)
    p.rect(x - 190, y - 42, x + 190, y + 38, fill=WHITE, outline=INK, w=7, r=40)
    p.poly([(x + 30, y + 10), (x - 45, y + 95), (x - 90, y + 95), (x - 45, y + 10)], fill=BLUE, outline=INK, w=6)
    for k in range(6):
        p.ellipse(x - 110 + k * 46, y - 10, 10, 10, fill=SKY1, outline=INK, w=3)
    n = int(24 * clamp((lt - 1.8) / 1.6))
    for k in range(n):
        banana(p, 165 + (k % 8) * 107, 770 + (k // 8) * 85, 0.27)


def sc_you(p, lt, t, ln):
    label(p, "PLOT TWIST", size=68, color=RED)
    pul = 1 + 0.05 * math.sin(lt * 6)
    p.ellipse(540, 740, 235 * pul, 225 * pul, fill=GLOW)
    person(p, 540, 800, 1.2, RED, [(110, -40), (-110, -40)])
    q = pop(p, 830, 570, lt, word_t(ln, "radioactive") - ln["s"])
    if q:
        trefoil(q, 850, 580, 85)


def sc_body(p, lt, t, ln):
    label(p, "TICKING ALL DAY LONG", size=54, color=RED)
    person(p, 310, 800, 1.2, RED, [(100, -30), (-100, -30)])
    for k in range(5):
        a = k * 1.3 + int(lt * 9); p.ellipse(310 + 45 * math.cos(a), 700 + 80 * math.sin(a * 1.7), 12, 12, fill=GLOW, outline=INK, w=3)
    p.rect(510, 560, 950, 740, fill=INK, r=24)
    p.text(730, 650, f"{int(4000 * min(lt, 9)):,}", 88, fill=GLOW)
    p.text(730, 795, "TICKS SO FAR", 46); p.text(730, 855, "(ABOUT 4,000 A SECOND)", 30, fill=GREY, fp=FONT_BOLD)


def sc_hug(p, lt, t, ln):
    label(p, "A RADIATION EVENT", size=58, color=RED)
    d = 170 - 95 * ease_out(clamp(lt / 1.2))
    p.ellipse(540, 730, 260, 225, fill=(225, 250, 190))
    person(p, 540 - d, 800, 1.15, RED, [(105, -75)]); person(p, 540 + d, 800, 1.15, BLUE, [(-105, -55)])
    q = pop(p, 540, 500, lt, word_t(ln, "worth") - ln["s"])
    if q:
        q.stamp(845, 610, "WORTH IT", 50, GREEN, 8)


def sc_extra(p, lt, t, ln):
    label(p, "NO BUILD-UP", size=62, color=GREEN)
    p.rect(620, 520, 830, 740, fill=WHITE, outline=INK, w=8, r=20)
    p.poly([(500, 740), (840, 740), (780, 880), (600, 880)], fill=WHITE, outline=INK, w=8)
    p.rect(610, 875, 780, 955, fill=WHITE, outline=INK, w=8, r=10)
    p.rect(485, 725, 850, 760, fill=(235, 238, 245), outline=INK, w=7, r=16)
    for k in range(4):
        f = loop(lt + k * 0.35, 1.4); x, y = 200 + 360 * f, 640 - 260 * f * (1 - f) + 60 * f
        atom(p, x, y, 32, "K", GLOW)
    p.text(270, 850, "BYE, EXTRA", 46, fill=BLUE); p.text(270, 905, "POTASSIUM", 46, fill=BLUE)


def sc_danger(p, lt, t, ln):
    label(p, "MILLIONS. AT ONCE.", size=58, color=RED)
    n = int(45 * clamp(lt / 2.8)); k = 0
    for row in range(9):
        for c in range(9 - row):
            if k >= n:
                return
            banana(p, 540 + (c - (8 - row) / 2) * 92, 935 - row * 53, 0.33); k += 1


def sc_stomach(p, lt, t, ln):
    label(p, "OFFICIAL COMPLAINT", size=56, color=RED)
    j = 5 * math.sin(lt * 20)
    p.line([(330 + j, 480), (350 + j, 600)], INK, 70, caps=False); p.line([(330 + j, 474), (350 + j, 600)], (240, 150, 160), 54, caps=False)
    p.ellipse(360 + j, 720, 180, 165, fill=(240, 150, 160), outline=INK, w=8)
    p.poly([(324 + j, 545), (377 + j, 545), (380 + j, 610), (330 + j, 610)], fill=(240, 150, 160))
    for sx in (-1, 1):
        p.ellipse(360 + sx * 55 + j, 705, 17, 21, fill=INK); p.line([(360 + sx * 85 + j, 650), (360 + sx * 32 + j, 672)], INK, 10)
    p.arc(360 + j, 800, 46, 30, 200, 340, INK, 8)
    p.rect(620, 520, 930, 910, fill=WHITE, outline=INK, w=7, r=12); p.text(775, 575, "DEAR YOU,", 42)
    for k, w in enumerate((240, 220, 245)):
        p.line([(655, 640 + k * 45), (655 + w, 640 + k * 45)], (190, 190, 200), 9)
    p.text(775, 800, "STOP.", 66, fill=RED); p.text(775, 865, "- Stomach", 36, fp=FONT_BOLD)


def sc_nuts(p, lt, t, ln):
    label(p, "THE REAL SHOW-OFF", size=56, color=ORANGE)
    g = 1 + 0.06 * math.sin(lt * 7)
    p.ellipse(620, 740, 240 * g, 215 * g, fill=GLOW)
    p.poly([(450, 830), (520, 640), (640, 560), (760, 640), (800, 800), (640, 890)], fill=(165, 105, 60), outline=INK, w=9)
    p.line([(640, 565), (625, 700), (640, 885)], (120, 72, 40), 7)
    for sx in (-1, 1):
        p.rect(630 + sx * 58 - 46, 690, 630 + sx * 58 + 46, 738, fill=INK, r=12)
    p.line([(590, 700), (670, 700)], INK, 10); p.arc(635, 785, 48, 30, 20, 160, INK, 8)
    banana(p, 235, 860, 0.62, "sad"); p.text(790, 945, "BRAZIL NUT", 44)


def sc_outro(p, lt, t, ln):
    label(p, "DANGEROUS?", size=66, color=RED)
    banana(p, 540, 730, 1.6)
    q = pop(p, 540, 930, lt, word_t(ln, "nope") - ln["s"])
    if q:
        q.stamp(540, 915, "NOPE", 84, GREEN, -6)


def sc_end(p, lt, t, ln):
    label(p, "TINY SUPERPOWER", size=60, color=BLUE)
    y = 720 + 14 * math.sin(lt * 3); f = 22 * math.sin(lt * 8)
    p.poly([(330, y - 60), (750, y - 60), (850 + f, y + 215), (540, y + 180), (230 + f, y + 215)], fill=RED, outline=INK, w=8)
    banana(p, 540, y, 1.6, "cool")


SCENES = {k: (globals()["sc_" + k], pose) for k, pose in dict(
    hook="shrug", potassium="point", weirdo="point", unstable="point", clicks="point", slow="point", port="point",
    guard="shrug", flight="point", you="shrug", body="point", hug="shrug", extra="point", danger="point",
    stomach="shrug", nuts="point", outro="shrug", end="point").items()}

if __name__ == "__main__":
    run_reel(HERE, SCENES, "banana.mp4", sys.argv)
