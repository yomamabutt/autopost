"""Render "Why your ears pop on a plane". Usage: python render.py [--stills t1,t2,..]"""
import math, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "tools"))
from engine import *  # noqa

GREY = (110, 110, 120)
DARK = (58, 60, 72)

PINK, PINK_D = (250, 190, 195), (205, 110, 125)
AIR = (120, 190, 255)
HAIR = (110, 70, 40)


def head(p, cx, cy, s=1.0, mood="happy", mouth=0.0, col=SKIN, hair=HAIR):
    p.ellipse(cx, cy, 100 * s, 108 * s, fill=col, outline=INK, w=6)
    p.pie(cx, cy - 20 * s, 104 * s, 96 * s, 180, 360, hair)
    p.arc(cx, cy - 20 * s, 104 * s, 96 * s, 180, 360, INK, 6)
    p.line([(cx - 104 * s, cy - 20 * s), (cx + 104 * s, cy - 20 * s)], INK, 6, caps=False)
    for sx in (-1, 1):
        p.ellipse(cx + sx * 104 * s, cy + 14 * s, 17 * s, 26 * s, fill=col, outline=INK, w=5)
        ex, ey = cx + sx * 38 * s, cy + 14 * s
        if mood in ("cry", "yawn"):
            p.arc(ex, ey, 17 * s, 12 * s, 200, 340, INK, 6)
        else:
            p.ellipse(ex, ey, 16 * s, 20 * s, fill=WHITE, outline=INK, w=4)
            p.ellipse(ex, ey + 2 * s, 7 * s, 9 * s, fill=INK)
    if mouth > 0:
        p.ellipse(cx, cy + 64 * s, 24 * s, 34 * s * mouth, fill=(150, 30, 40), outline=INK, w=5)
    elif mood == "sad":
        p.arc(cx, cy + 78 * s, 30 * s, 20 * s, 200, 340, INK, 6)
    else:
        p.arc(cx, cy + 52 * s, 32 * s, 22 * s, 20, 160, INK, 6)


def plane(p, x, y, s=1.0, tilt=0.0):
    c, n = math.cos(tilt), math.sin(tilt)
    R = lambda pts: [(x + (a * c - b * n) * s, y + (a * n + b * c) * s) for a, b in pts]
    p.poly(R([(-165, -10), (-215, -95), (-165, -95), (-105, -30)]), fill=BLUE, outline=INK, w=6)
    p.poly(R([(-185, -25), (-150, -42), (120, -42), (175, -20), (195, 8), (160, 30), (-120, 34)]), fill=WHITE, outline=INK, w=7)
    p.poly(R([(30, 5), (-50, 100), (-95, 100), (-45, 5)]), fill=BLUE, outline=INK, w=6)
    for k in range(6):
        q = R([(-95 + k * 38, -14)])[0]
        p.ellipse(q[0], q[1], 9 * s, 9 * s, fill=AIR, outline=INK, w=3)


def ear(p, lt, bulge=0.0, open_=0.0, inside=6, wob=0.0):
    """Cross-section: ear canal (left), eardrum, middle-ear room, tube to the nose."""
    p.rect(110, 470, 970, 970, fill=PINK, outline=INK, w=6, r=30)
    p.rect(110, 590, 480, 690, fill=WHITE)
    p.line([(110, 590), (480, 590)], INK, 6, caps=False); p.line([(110, 690), (480, 690)], INK, 6, caps=False)
    w = 9 + 26 * open_
    p.line([(690, 720), (770, 850), (930, 920)], INK, w + 12, caps=False)
    p.line([(690, 720), (770, 850), (930, 920)], WHITE if open_ > 0.1 else PINK_D, w, caps=False)
    p.ellipse(610, 640, 140, 118, fill=WHITE, outline=INK, w=7)
    p.rect(462, 594, 500, 686, fill=WHITE)
    for k in range(inside):
        a = k * 2.4 + lt * 1.5
        p.ellipse(615 + math.cos(a) * (32 + 9 * k), 640 + math.sin(a * 1.3) * 60, 11, 11, fill=AIR, outline=INK, w=3)
    b = bulge * 75 + wob * 14 * math.sin(lt * 30)
    p.line([(484 - b * (1 - ((k - 6) / 6) ** 2), 588 + 104 * k / 12) for k in range(13)], RED, 15)


def out_air(p, lt, n, push=True):
    for k in range(n):
        x = 135 + ((k * 83 + lt * (70 if push else 25)) % 260)
        p.ellipse(x, 614 + (k * 37) % 54, 11, 11, fill=AIR, outline=INK, w=3)


# ----------------------------------------------------------------- scenes ---
def sc_hook(p, lt, t, ln):
    p.rect(110, 360, 970, 540, fill=YELLOW, outline=INK, w=6, r=28)
    p.text(540, 415, "WHY DO YOUR EARS", 58); p.text(540, 495, "POP ON A PLANE?", 62, fill=RED)
    head(p, 540, 770, 1.35, "sad")
    for sx in (-1, 1):
        q = pop(p, 540 + sx * 300, 720, lt, 0.7 + 0.25 * (sx > 0))
        if q:
            q.stamp(540 + sx * 300, 720, "POP!", 54, RED, 14 * sx)


def sc_room(p, lt, t, ln):
    label(p, "A TINY ROOM OF AIR", size=56, color=BLUE)
    ear(p, lt)
    p.arrow(400, 850, 468, 722, RED, 9, 24); p.text(330, 890, "EARDRUM", 42, fill=RED)
    p.text(620, 500, "AIR ROOM", 38, fill=NAVY)


def sc_equal(p, lt, t, ln):
    label(p, "EVERYBODY'S HAPPY", size=56, color=GREEN)
    ear(p, lt); out_air(p, lt, 6, False)
    p.arrow(200, 800, 400, 800, BLUE, 16, 34)
    p.text(300, 860, "PUSH", 46, fill=BLUE); p.text(300, 915, "= PUSH BACK", 40, fill=GREEN)


def sc_climb(p, lt, t, ln):
    label(p, "UP GOES THE PLANE", size=56, color=BLUE)
    u = ease_out(clamp(lt / 3.2))
    plane(p, 360 + 130 * u, 830 - 190 * u, 1.15, -0.32)
    p.rect(850, 480, 910, 930, fill=WHITE, outline=INK, w=6, r=14)
    p.rect(858, 488 + 270 * u, 902, 922, fill=RED, r=10)
    p.text(850, 962, "PRESSURE", 34, fill=RED)


def sc_cabin(p, lt, t, ln):
    label(p, "CABIN = TALL MOUNTAIN", size=52, color=BLUE)
    p.poly([(140, 960), (540, 540), (940, 960)], fill=(150, 160, 175), outline=INK, w=8)
    p.poly([(540, 540), (450, 635), (505, 618), (545, 655), (585, 618), (632, 637)], fill=WHITE, outline=INK, w=6)
    # an airline seat on the summit
    p.rect(490, 445, 520, 540, fill=BLUE, outline=INK, w=5, r=10); p.rect(490, 515, 590, 545, fill=BLUE, outline=INK, w=5, r=8)
    p.text(540, 800, "ABOUT 6,000-8,000 FT", 44, fill=WHITE, stroke=6)


def sc_bulge(p, lt, t, ln):
    label(p, "EARDRUM PUSHED OUT", size=54, color=RED)
    ear(p, lt, ease_out(clamp((lt - 0.8) / 1.5)), inside=9); out_air(p, lt, 2, False)
    p.arrow(420, 800, 240, 800, RED, 16, 36)
    p.text(330, 870, "TINY BALLOON", 40, fill=RED)


def sc_muffle(p, lt, t, ln):
    label(p, "SOUNDS UNDERWATER", size=56, color=BLUE)
    p.rect(110, 460, 970, 970, fill=(150, 205, 245), outline=INK, w=6, r=30)
    head(p, 330, 730 + 8 * math.sin(lt * 2), 1.15, "sad")
    for k in range(5):
        ph = loop(lt + k * 0.37, 1.8)
        p.ellipse(190 + k * 70, 930 - 420 * ph, 10 + 3 * k, 10 + 3 * k, fill=WHITE, outline=INK, w=3)
    p.rect(520, 610, 930, 790, fill=WHITE, outline=INK, w=6, r=36)
    p.text(725, 672, "chkn r pasta?", 48, fp=FONT_BOLD); p.text(725, 735, "(blub blub)", 38, fill=GREY, fp=FONT_BOLD)


def sc_tube(p, lt, t, ln):
    label(p, "THE EMERGENCY EXIT", size=56, color=GREEN)
    ear(p, lt, 0.6, inside=8)
    p.rect(690, 500, 930, 575, fill=GREEN, outline=INK, w=6, r=14); p.text(810, 538, "EXIT", 52, fill=WHITE)
    p.arrow(850, 600, 800 + 8 * math.sin(lt * 7), 800, GREEN, 12, 30)
    p.text(390, 880, "EUSTACHIAN TUBE", 42, fill=NAVY)


def sc_throat(p, lt, t, ln):
    label(p, "EAR + NOSE: CONNECTED", size=50, color=BLUE)
    p.ellipse(500, 710, 255, 235, fill=SKIN, outline=INK, w=8)
    p.pie(500, 700, 262, 238, 165, 318, HAIR); p.arc(500, 700, 262, 238, 165, 318, INK, 8)
    p.ellipse(500, 760, 205, 160, fill=SKIN)
    p.ellipse(752, 742, 52, 40, fill=SKIN, outline=INK, w=8); p.ellipse(722, 738, 42, 46, fill=SKIN)
    p.arc(640, 830, 60, 34, 30, 140, INK, 8)
    p.ellipse(630, 640, 22, 28, fill=WHITE, outline=INK, w=5); p.ellipse(637, 643, 10, 12, fill=INK)
    p.ellipse(370, 720, 46, 64, fill=PINK, outline=INK, w=7)
    k = ease_out(clamp((lt - 0.5) / 1.4))
    p.line([(405, 725), (405 + 345 * k, 725 + 27 * k)], RED, 16)
    q = pop(p, 800, 530, lt, word_t(ln, "gross") - ln["s"])
    if q:
        q.stamp(800, 520, "GROSS", 58, GREEN, 8)


def sc_popping(p, lt, t, ln):
    k = word_t(ln, "opens") - ln["s"]; o = ease_out(clamp((lt - k) / 0.25))
    label(p, "OPEN!" if o > 0.3 else "SQUEEZED SHUT...", size=58, color=GREEN if o > 0.3 else GREY)
    ear(p, lt, 1 - o, o, inside=8 if o < 0.5 else 5)
    if o > 0.3:
        for j in range(4):
            f = loop(lt + j * 0.2, 0.8)
            p.ellipse(770 + 150 * f, 850 + 66 * f, 11, 11, fill=AIR, outline=INK, w=3)
    q = pop(p, 300, 830, lt, word_t(ln, "pop") - ln["s"])
    if q:
        q.stamp(300, 840, "POP!", 92, RED, -10)


def sc_landing(p, lt, t, ln):
    label(p, "LANDING: PUSHED IN", size=56, color=RED)
    ear(p, lt, -0.9 * ease_out(clamp((lt - 1.5) / 1.4)), inside=3); out_air(p, lt, 10)
    p.arrow(210, 800, 400, 800, RED, 16, 36); p.text(315, 870, "MORE PRESSURE", 35, fill=RED)
    plane(p, 800, 540, 0.5, 0.25)


def sc_door(p, lt, t, ln):
    label(p, "THE STUBBORN DOOR", size=56, color=BLUE)
    p.rect(590, 480, 830, 940, fill=(190, 130, 80), outline=INK, w=8, r=12)
    p.ellipse(800, 720, 13, 13, fill=YELLOW, outline=INK, w=4)
    p.ellipse(665, 640, 16, 22, fill=INK); p.ellipse(755, 640, 16, 22, fill=INK)
    p.line([(640, 600), (685, 616)], INK, 9); p.line([(780, 600), (735, 616)], INK, 9)
    p.arc(710, 775, 40, 26, 200, 340, INK, 8)
    p.text(310, 560, "OUT: SURE", 54, fill=GREEN); p.arrow(480, 640, 170 - 10 * math.sin(lt * 6), 640, GREEN, 14, 32)
    p.text(310, 780, "IN: NOPE", 54, fill=RED); p.arrow(150, 860, 480 + 18 * abs(math.sin(lt * 6)), 860, RED, 14, 32)


def sc_baby(p, lt, t, ln):
    label(p, "NOBODY TOLD THEM", size=56, color=BLUE)
    s = 1.5 + 0.03 * math.sin(lt * 20)
    head(p, 540, 710, s, "cry", 0.9 + 0.2 * math.sin(lt * 15), hair=SKIN)
    p.arc(540, 560, 30, 34, 200, 420, HAIR, 9)
    for sx in (-1, 1):
        for k in range(2):
            f = loop(lt + k * 0.4, 0.8)
            p.ellipse(540 + sx * (75 + 90 * f), 755 + 130 * f, 12, 17, fill=AIR, outline=INK, w=3)
    p.text(250, 530, "WAAA", 62, fill=RED); p.text(845, 560, "AAAH!", 62, fill=RED)


def sc_gum(p, lt, t, ln):
    label(p, "OPEN THE TUBE", size=58, color=GREEN)
    a, b = word_t(ln, "sip") - ln["s"], word_t(ln, "fake") - ln["s"]
    for i, (x, t0, txt) in enumerate([(240, 0.1, "CHEW"), (540, a, "SIP"), (840, b, "YAWN")]):
        q = pop(p, x, 690, lt, t0)
        if not q:
            continue
        q.rect(x - 130, 500, x + 130, 910, fill=(240, 247, 255), outline=INK, w=6, r=26)
        q.text(x, 860, txt, 50, fill=BLUE)
        if i == 0:
            q.rect(x - 75, 640, x + 75, 700, fill=(255, 130, 180), outline=INK, w=6, r=14); q.text(x, 670, "GUM", 36, fill=WHITE)
        elif i == 1:
            q.poly([(x - 60, 580), (x + 60, 580), (x + 45, 770), (x - 45, 770)], fill=AIR, outline=INK, w=6)
            q.line([(x + 10, 740), (x + 45, 530)], RED, 11)
        else:
            head(q, x, 670, 0.85, "yawn", 0.9)


def sc_yawn(p, lt, t, ln):
    label(p, "YAWNS ARE CONTAGIOUS", size=50, color=RED)
    for k in range(4):
        x = 200 + k * 227; on = clamp((lt - 0.6 - k * 0.6) / 0.35)
        p.rect(x - 92, 690, x + 92, 950, fill=BLUE, outline=INK, w=6, r=24)
        head(p, x, 660, 0.82, "yawn" if on > 0.4 else "happy", 0.95 * on, hair=[HAIR, INK, ORANGE, GREY][k])
    if lt > 3:
        p.text(540, 510, "ROW 12 IS DOWN", 48, fill=RED)


def sc_cold(p, lt, t, ln):
    label(p, "GOT A COLD? OUCH.", size=56, color=RED)
    ear(p, lt, -0.7, 0.0, inside=3, wob=0.3)
    pul = 22 + 5 * math.sin(lt * 6)
    p.line([(700, 740), (770, 850), (900, 908)], RED, pul)
    p.text(590, 910, "SWOLLEN", 48, fill=RED); p.text(300, 800, "OW", 80, fill=RED)


def sc_outro(p, lt, t, ln):
    label(p, "NOT BROKEN", size=64, color=GREEN)
    head(p, 500, 720, 1.6); check(p, 810, 720, 80)


def sc_end(p, lt, t, ln):
    label(p, "A VERY FANCY BURP", size=56, color=BLUE)
    head(p, 540, 700, 1.6)
    p.ellipse(540, 745, 16, 12, fill=SKIN, outline=INK, w=5)
    t0 = word_t(ln, "burping") - ln["s"]
    if lt > t0:
        for sx in (-1, 1):
            for k in range(3):
                f = loop(lt + k * 0.3, 0.9)
                p.ellipse(540 + sx * (30 + 190 * f), 770 + 110 * f, 14 + 24 * f, 12 + 18 * f, fill=(200, 235, 200), outline=INK, w=4)
    q = pop(p, 840, 530, lt, t0)
    if q:
        q.stamp(835, 530, "BURP", 64, GREEN, 10)


SCENES = {k: (globals()["sc_" + k], pose) for k, pose in dict(
    hook="shrug", room="point", equal="point", climb="point", cabin="point", bulge="point", muffle="shrug",
    tube="point", throat="shrug", popping="point", landing="point", door="point", baby="shrug", gum="point",
    yawn="shrug", cold="point", outro="idle", end="shrug").items()}

if __name__ == "__main__":
    run_reel(HERE, SCENES, "ears.mp4", sys.argv)
