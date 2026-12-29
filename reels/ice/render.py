"""Render "Why does ice float?". Usage: python render.py [--stills t1,t2,..]"""
import math, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "tools"))
from engine import *  # noqa

GREY = (110, 110, 120)
DARK = (58, 60, 72)

ICE = (190, 228, 250)
WATER = (90, 165, 235)
DEEP = (50, 115, 200)
OXY, HYD = (232, 80, 80), (250, 250, 250)


def cube(p, cx, cy, s=1.0, mood="happy"):
    p.rect(cx - 95 * s, cy - 95 * s, cx + 95 * s, cy + 95 * s, fill=ICE, outline=INK, w=7, r=26 * s)
    p.line([(cx - 68 * s, cy - 40 * s), (cx - 68 * s, cy - 68 * s), (cx - 35 * s, cy - 68 * s)], WHITE, 9)
    for sx in (-1, 1):
        p.ellipse(cx + sx * 32 * s, cy - 8 * s, 10 * s, 13 * s, fill=INK)
    if mood == "sad":
        p.arc(cx, cy + 48 * s, 28 * s, 18 * s, 200, 340, INK, 6)
    elif mood == "flat":
        p.line([(cx - 22 * s, cy + 36 * s), (cx + 22 * s, cy + 36 * s)], INK, 6)
    else:
        p.arc(cx, cy + 24 * s, 28 * s, 20 * s, 20, 160, INK, 6)


def mol(p, x, y, ang, s=1.0):
    for d in (-0.91, 0.91):
        p.ellipse(x + math.cos(ang + d) * 30 * s, y + math.sin(ang + d) * 30 * s, 16 * s, 16 * s, fill=HYD, outline=INK, w=4)
    p.ellipse(x, y, 27 * s, 27 * s, fill=OXY, outline=INK, w=5)


def fish(p, x, y, s=1.0, col=ORANGE, d=1):
    p.poly([(x - d * 45 * s, y), (x - d * 92 * s, y - 34 * s), (x - d * 92 * s, y + 34 * s)], fill=col, outline=INK, w=5)
    p.ellipse(x, y, 62 * s, 38 * s, fill=col, outline=INK, w=6)
    p.ellipse(x + d * 30 * s, y - 8 * s, 10 * s, 12 * s, fill=WHITE, outline=INK, w=3)
    p.ellipse(x + d * 33 * s, y - 7 * s, 5 * s, 6 * s, fill=INK)


def sea(p, y, lt, bottom=985, col=WATER):
    pts = [(90 + k * 20, y + 7 * math.sin(k * 0.55 + lt * 3)) for k in range(46)]
    p.poly(pts + [(990, bottom), (90, bottom)], fill=col)
    p.line(pts, INK, 6)


HEX = [(math.cos(math.pi / 6 + k * math.pi / 3), math.sin(math.pi / 6 + k * math.pi / 3)) for k in range(6)]


def ring(p, cx, cy, r, s=1.0, grow=1.0):
    pts = [(cx + x * r, cy + y * r) for x, y in HEX]
    for k in range(6):
        a, b = pts[k], pts[(k + 1) % 6]
        p.line([a, (a[0] + (b[0] - a[0]) * grow, a[1] + (b[1] - a[1]) * grow)], BLUE, 9)
    for k, (x, y) in enumerate(pts):
        mol(p, x, y, math.pi / 6 + k * math.pi / 3, s)


# ----------------------------------------------------------------- scenes ---
def sc_hook(p, lt, t, ln):
    p.rect(110, 360, 970, 540, fill=YELLOW, outline=INK, w=6, r=28)
    p.text(540, 415, "WHY DOES ICE FLOAT?", 58)
    p.text(540, 495, "IT SHOULD SINK!", 60, fill=RED)
    sea(p, 760, lt)
    cube(p, 540, 842 + 10 * math.sin(lt * 3), 1.15)


def sc_normal(p, lt, t, ln):
    label(p, "MOST THINGS: SOLID SINKS", size=48, color=BLUE)
    p.rect(300, 470, 780, 930, fill=(255, 226, 150), outline=INK, w=8, r=30)
    y = 520 + 330 * ease_out(clamp((lt - 0.8) / 2.2))
    p.rect(455, y - 50, 625, y + 50, fill=(240, 180, 50), outline=INK, w=7, r=16)
    p.arrow(850, 560, 850, 840, RED, 14, 34)
    p.text(880, 905, "SINKS", 38, fill=RED)


def sc_weird(p, lt, t, ln):
    label(p, "WATER: NO THANKS", size=58, color=RED)
    s = 1.0 + 0.55 * ease_out(clamp((lt - 1.3) / 1.2))
    cube(p, 540, 670, s, "flat" if lt < 1.3 else "happy")
    if lt > 1.5:
        p.text(540, 925, "GETS BIGGER", 58, fill=BLUE)


def sc_liquid(p, lt, t, ln):
    label(p, "LIQUID: A MESSY CROWD", size=52, color=BLUE)
    for k in range(17):
        x = 215 + (k % 6) * 130 + 34 * math.sin(lt * 3.1 + k * 2.3) + (k // 6) * 22
        y = 540 + (k // 6) * 140 + 30 * math.cos(lt * 2.7 + k * 1.7)
        mol(p, x, y, k * 1.9 + lt * 2)


def sc_grip(p, lt, t, ln):
    label(p, "EACH ONE IS STICKY", size=56, color=BLUE)
    gap = 230 - 95 * ease_out(loop(lt, 1.6) * 1.6)
    mol(p, 540 - gap, 660, 0, 2.6); mol(p, 540 + gap, 660, 0, 2.6)
    p.line([(540 - gap + 100, 660), (540 + gap - 80, 660)], YELLOW, 14)
    p.text(540, 900, "LIKE TINY MAGNETS", 52, fill=RED)


def sc_hexa(p, lt, t, ln):
    label(p, "ICE: SIX-SIDED RINGS", size=54, color=BLUE)
    ring(p, 540, 710, 205, 1.5, ease_out(clamp((lt - 0.6) / 1.4)))


def sc_gap(p, lt, t, ln):
    label(p, "FULL OF EMPTY SPACE", size=54, color=BLUE)
    ring(p, 540, 710, 205, 1.3)
    pul = 1 + 0.06 * math.sin(lt * 7)
    p.ellipse(540, 710, 112 * pul, 112 * pul, fill=YELLOW, outline=INK, w=6)
    p.text(540, 690, "EMPTY", 46); p.text(540, 738, "NOBODY HOME", 22)


def sc_nine(p, lt, t, ln):
    label(p, "SAME WATER, MORE ROOM", size=50, color=BLUE)
    g = ease_out(clamp((lt - 0.8) / 1.0))
    p.rect(200, 560, 440, 860, fill=WATER, outline=INK, w=7, r=14)
    p.rect(640, 560 - 27 * g, 880, 860, fill=ICE, outline=INK, w=7, r=14)
    p.line([(170, 560), (910, 560)], RED, 5)
    p.text(320, 915, "WATER", 46); p.text(760, 915, "ICE", 46)
    q = pop(p, 760, 700, lt, 1.4)
    if q:
        q.text(760, 700, "+9%", 86, fill=RED)


def sc_same(p, lt, t, ln):
    label(p, "LESS DENSE = FLOATS", size=56, color=GREEN)
    sea(p, 720, lt)
    y = 806 + 70 * (1 - ease_out(clamp((lt - 0.5) / 1.6))) + 8 * math.sin(lt * 3)
    cube(p, 540, y - 10, 1.1)


def berg(p, y, s=1.0):
    P = lambda pts: [(540 + a * s, y + b * s) for a, b in pts]
    p.poly(P([(-215, 0), (-250, 90), (-150, 200), (-30, 265), (110, 220), (235, 110), (205, 0)]), fill=(150, 205, 240), outline=INK, w=7)
    p.poly(P([(-85, 0), (-50, -62), (-5, -45), (30, -92), (90, 0)]), fill=WHITE, outline=INK, w=7)


def sc_berg(p, lt, t, ln):
    label(p, "JUST THE TIP", size=60, color=BLUE)
    sea(p, 600, lt, col=DEEP)
    berg(p, 604 + 6 * math.sin(lt * 2), 1.15)
    p.text(850, 520, "ABOUT 10%", 38, fill=RED)
    q = pop(p, 540, 740, lt, word_t(ln, "ninety") - ln["s"])
    if q:
        q.text(540, 735, "ABOUT 90%", 58, fill=INK)


def sc_introvert(p, lt, t, ln):
    label(p, "WORLD'S COLDEST INTROVERT", size=44, color=GREY)
    sea(p, 640, lt, col=DEEP)
    berg(p, 640, 1.1)
    for sx in (-1, 1):
        look = 10 * math.sin(lt * 2.5)
        p.ellipse(540 + sx * 60, 735, 28, 32, fill=WHITE, outline=INK, w=5)
        p.ellipse(540 + sx * 60 + look, 740, 13, 14, fill=INK)
    p.line([(510, 815), (570, 815)], INK, 8)
    p.rect(610, 455, 960, 565, fill=WHITE, outline=INK, w=6, r=28)
    p.poly([(650, 562), (700, 562), (620, 610)], fill=WHITE, outline=INK, w=5)
    p.rect(655, 548, 696, 562, fill=WHITE)
    p.text(785, 510, "go away pls", 46, fp=FONT_BOLD)


def sc_soda(p, lt, t, ln):
    label(p, "SODA IN THE FREEZER", size=54, color=BLUE)
    boom = word_t(ln, "boom") - ln["s"]
    if lt < boom:
        j = 5 * math.sin(lt * 45) * clamp(lt / boom); b = 1 + 0.12 * clamp(lt / boom)
        p.rect(540 - 95 * b + j, 520, 540 + 95 * b + j, 880, fill=RED, outline=INK, w=8, r=34)
        p.rect(540 - 70 + j, 500, 540 + 70 + j, 528, fill=(200, 205, 215), outline=INK, w=6, r=8)
        p.text(540 + j, 700, "SODA", 56, fill=WHITE)
    else:
        k = ease_out_back((lt - boom) / 0.3)
        pts = [(540 + math.cos(a * math.pi / 12) * (330 if a % 2 else 200) * k, 690 + math.sin(a * math.pi / 12) * (270 if a % 2 else 165) * k) for a in range(24)]
        p.poly(pts, fill=ORANGE, outline=INK, w=8)
        q = p.scaled(540, 690, max(k, 0.05)); q.text(540, 690, "BOOM!", 104, fill=WHITE, stroke=9)


def lake(p, lt, froz=1.0):
    p.poly([(90, 560), (990, 560), (930, 860), (760, 975), (320, 975), (150, 860)], fill=WATER, outline=INK, w=7)
    if froz > 0.02:
        p.rect(100, 556, 980, 556 + 70 * froz, fill=ICE, outline=INK, w=6, r=10)


def sc_lake(p, lt, t, ln):
    label(p, "FREEZES FROM THE TOP", size=54, color=BLUE)
    lake(p, lt, ease_out(clamp((lt - 1.2) / 2.0)))
    p.arrow(540, 690, 540, 820, RED, 14, 34)


def sc_blanket(p, lt, t, ln):
    label(p, "A BLANKET MADE OF ICE", size=52, color=BLUE)
    lake(p, lt)
    p.text(540, 592, "COLD OUT HERE", 38, fill=NAVY)
    p.text(540, 770, "STILL LIQUID", 60, fill=WHITE, stroke=6)


def sc_fish(p, lt, t, ln):
    label(p, "COMPLETELY UNBOTHERED", size=50, color=GREEN)
    lake(p, lt)
    fish(p, 400 + 60 * math.sin(lt * 1.3), 740 + 10 * math.sin(lt * 3), 1.5)
    fish(p, 690 + 40 * math.sin(lt * 1.1 + 2), 860 + 8 * math.sin(lt * 2.6), 1.0, YELLOW, -1)
    p.rect(590, 655, 860, 735, fill=WHITE, outline=INK, w=5, r=26)
    p.text(725, 695, "vibing", 46, fp=FONT_BOLD)


def sc_sink(p, lt, t, ln):
    label(p, "IF ICE SANK...", size=60, color=RED)
    lake(p, lt, 0)
    top = 965 - 190 * ease_out(clamp(lt / 3.0))
    f = (top - 860) / 115 if top > 860 else 0
    xl = 150 + 170 * f if top > 860 else 90 + 60 * (top - 560) / 300
    pts = [(xl, top), (1080 - xl, top)] + ([(930, 860)] if top < 860 else []) + [(760, 972), (320, 972)] + ([(150, 860)] if top < 860 else [])
    p.poly(pts, fill=ICE, outline=INK, w=6)
    fish(p, 540 + 25 * math.sin(lt * 14), top - 90, 1.3)
    p.text(790, 640, "UM... GUYS?", 40, fill=WHITE, stroke=5)


def glass(p, lt, y0=560, mood="happy"):
    p.poly([(350, 480), (730, 480), (690, 950), (390, 950)], fill=(235, 245, 252), outline=INK, w=8)
    p.poly([(360, y0 + 50), (720, y0 + 50), (686, 940), (394, 940)], fill=(150, 205, 245))
    cube(p, 465, y0 + 104 + 8 * math.sin(lt * 3), 0.72, mood)
    cube(p, 620, y0 + 102 + 8 * math.sin(lt * 3 + 1.5), 0.68, mood)


def sc_outro(p, lt, t, ln):
    label(p, "SHOW SOME RESPECT", size=56, color=BLUE)
    glass(p, lt)
    q = pop(p, 840, 560, lt, word_t(ln, "clinks") - ln["s"])
    if q:
        q.stamp(850, 560, "CLINK!", 48, ORANGE, 12)


def sc_end(p, lt, t, ln):
    label(p, "RULE BREAKER", size=64, color=RED)
    sea(p, 620, lt)
    y = 728 + 8 * math.sin(lt * 3)
    cube(p, 540, y, 1.5)
    for sx in (-1, 1):
        p.rect(540 + sx * 50 - 42, y - 40, 540 + sx * 50 + 42, y + 8, fill=INK, r=12)
    p.line([(498, y - 28), (582, y - 28)], INK, 10)
    fish(p, 220, 890, 0.9); fish(p, 860, 890, 0.9, YELLOW, -1)


SCENES = {k: (globals()["sc_" + k], pose) for k, pose in dict(
    hook="shrug", normal="point", weird="shrug", liquid="point", grip="point", hexa="point", gap="point",
    nine="point", same="point", berg="point", introvert="shrug", soda="shrug", lake="point", blanket="point",
    fish="idle", sink="shrug", outro="point", end="point").items()}

if __name__ == "__main__":
    run_reel(HERE, SCENES, "ice.mp4", sys.argv)
