import math
OUT = "#6A566F"
SW = 2.4
B = []   # back layer
F = []   # front layer


def _a(**k):
    return "".join(' %s="%s"' % (a.replace("_", "-"), v) for a, v in k.items())


def R(x, y, w, h, fill, r=0, L=None, **k):
    (L if L is not None else B).append('<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="%s"%s/>' % (x, y, w, h, r, fill, _a(**k)))


def P(d, fill, L=None, **k):
    (L if L is not None else B).append('<path d="%s" fill="%s"%s/>' % (d, fill, _a(**k)))


def E(cx, cy, rx, ry, fill, L=None, **k):
    (L if L is not None else B).append('<ellipse cx="%g" cy="%g" rx="%g" ry="%g" fill="%s"%s/>' % (cx, cy, rx, ry, fill, _a(**k)))


def Ln(x1, y1, x2, y2, L=None, **k):
    (L if L is not None else B).append('<line x1="%g" y1="%g" x2="%g" y2="%g"%s/>' % (x1, y1, x2, y2, _a(**k)))


def T(x, y, txt, size, fill=OUT, L=None, weight=700, anchor="middle", rot=0):
    tr = ' transform="rotate(%g %g %g)"' % (rot, x, y) if rot else ""
    (L if L is not None else B).append('<text x="%g" y="%g" font-size="%g" fill="%s" stroke="none" font-weight="%d" text-anchor="%s" font-family="KKH210,sans-serif"%s>%s</text>' % (x, y, size, fill, weight, anchor, tr, txt))


def G(open_=True, L=None, **k):
    (L if L is not None else B).append("<g%s>" % _a(**k) if open_ else "</g>")


# ---------- props ----------
def plant(x, yb, h=80, L=None, pot="#F6F1E8", dark=False):
    ph = h * .22
    pw = h * .15
    P("M%g %g L%g %g L%g %g L%g %g Z" % (x - pw, yb - ph, x + pw, yb - ph, x + pw * .72, yb, x - pw * .72, yb), pot, L)
    R(x - pw * 1.08, yb - ph - h * .04, pw * 2.16, h * .06, pot, h * .02, L)
    g1, g2 = ("#6FC06E", "#52A15A")
    top = yb - ph - h * .02
    leaves = [(-.0, -.62, 0, .13), (-.22, -.46, -35, .11), (.22, -.46, 35, .11), (-.1, -.3, -18, .1), (.12, -.28, 20, .1), (-.3, -.22, -62, .09), (.3, -.2, 62, .09)]
    for dx, dy, rot, rw in leaves:
        cx, cy = x + dx * h * .55, top + dy * h
        (L if L is not None else B).append('<g transform="rotate(%g %g %g)"><ellipse cx="%g" cy="%g" rx="%g" ry="%g" fill="%s"/><path d="M%g %g L%g %g" stroke="%s" stroke-width="1.4" fill="none"/></g>' % (rot, cx, cy, cx, cy, rw * h * .9, h * .2, g1 if dx >= 0 else g2, cx, cy + h * .17, cx, cy - h * .15, "#3E8548"))


def window_(x, y, w, h, night=False, L=None, bars=True):
    R(x - 5, y - 5, w + 10, h + 10, "#FFFDF8", 5, L)
    R(x, y, w, h, "url(#gnight)" if night else "url(#gday)", 3, L)
    if night:
        rnd = [(.1, .15), (.35, .1), (.6, .2), (.82, .08), (.5, .3), (.2, .3)]
        for a, b in rnd:
            B.append('<circle cx="%g" cy="%g" r="1.6" fill="#FFF3B8" stroke="none"/>' % (x + a * w, y + b * h))
        bx = x
        k = 0
        for bw, bh in [(.12, .4), (.1, .55), (.14, .35), (.1, .6), (.12, .45), (.1, .3), (.14, .5), (.1, .38)]:
            B.append('<rect x="%g" y="%g" width="%g" height="%g" fill="#4E4B93" stroke="none"/>' % (bx, y + h - bh * h, bw * w, bh * h))
            for j in range(3):
                B.append('<rect x="%g" y="%g" width="3" height="4" fill="#FFE9A0" stroke="none"/>' % (bx + bw * w * .3, y + h - bh * h + 8 + j * 12))
            bx += bw * w
    else:
        P("M%g %g L%g %g L%g %g L%g %g Z" % (x + w * .15, y + h, x + w * .35, y, x + w * .5, y, x + w * .3, y + h), "#FFFFFF", L, opacity=".35", stroke="none")
        # clouds
        E(x + w * .7, y + h * .28, w * .12, h * .08, "#FFFFFF", L, stroke="none")
        E(x + w * .8, y + h * .24, w * .09, h * .07, "#FFFFFF", L, stroke="none")
    if bars:
        Ln(x + w / 2, y, x + w / 2, y + h, L)
    R(x, y, w, h, "none", 3, L)


def picture(x, y, w, h, kind=0, L=None):
    R(x, y, w, h, "#F7DDB0", 3, L)
    R(x + 5, y + 5, w - 10, h - 10, "#DDEBFA" if kind != 2 else "#FBE3E8", 2, L)
    if kind == 0:
        P("M%g %g Q%g %g %g %g T%g %g L%g %g Z" % (x + 5, y + h - 5, x + w * .3, y + h * .35, x + w * .5, y + h * .65, x + w - 5, y + h * .45, x + w - 5, y + h - 5), "#8FCB8A", L, stroke="none")
        B.append('<circle cx="%g" cy="%g" r="%g" fill="#FFE59A" stroke="none"/>' % (x + w * .72, y + h * .3, h * .1))
    elif kind == 1:
        for i, (a, b) in enumerate([(.2, .45), (.4, .3), (.6, .5), (.78, .38)]):
            B.append('<rect x="%g" y="%g" width="%g" height="%g" fill="%s" stroke="none"/>' % (x + w * a - 4, y + h - 5 - h * b, 9, h * b, ["#9AA5E8", "#7C86D8", "#B4BBF0", "#8F98E2"][i]))
    else:
        P("M%g %g C%g %g %g %g %g %g C%g %g %g %g %g %g Z" % (x + w / 2, y + h * .72, x + w * .2, y + h * .5, x + w * .3, y + h * .2, x + w / 2, y + h * .38, x + w * .7, y + h * .2, x + w * .8, y + h * .5, x + w / 2, y + h * .72), "#F5A5B3", L)


def shelf(x, yb, w, h, L=None, rows=3):
    R(x, yb - h, w, h, "#E8C79C", 4, L)
    R(x + 5, yb - h + 5, w - 10, h - 10, "#C99C6C", 2, L)
    rh = (h - 10) / rows
    cols = ["#7FA6E0", "#F5A5B3", "#8FCB8A", "#F6D27E", "#B79BE0", "#EF8E9C", "#6DBB9C"]
    for r in range(rows):
        by = yb - h + 5 + (r + 1) * rh
        bx = x + 8
        i = (r * 3) % 7
        while bx < x + w - 12:
            bw = 6 + (i * 3) % 5
            bh = rh * (.55 + ((i * 7) % 4) * .1)
            B.append('<rect x="%g" y="%g" width="%g" height="%g" fill="%s" stroke-width="1.6"/>' % (bx, by - bh - 2, bw, bh, cols[i % 7]))
            bx += bw + 1
            i += 1
        R(x + 5, by - 3, w - 10, 4, "#E8C79C", 0, L, stroke_width=1.6)


def lamp(x, yb, h=150, L=None, shade="#FFE7A8"):
    E(x, yb - 4, 16, 5, "#8E7C98", L)
    Ln(x, yb - 4, x, yb - h + 30, L, stroke_width=3.5)
    P("M%g %g L%g %g L%g %g L%g %g Z" % (x - 14, yb - h + 34, x + 14, yb - h + 34, x + 24, yb - h, x - 24, yb - h), shade, L)


def monitor(x, yb, w=52, L=None):
    # front-facing monitor sitting on desk, yb = desk top
    h = w * .66
    R(x - w / 2, yb - 10 - h, w, h, "#3E4160", 4, L)
    R(x - w / 2 + 4, yb - 10 - h + 4, w - 8, h - 8, "#7FB6E8", 2, L, stroke="none")
    Ln(x - w * .3, yb - 10 - h * .75, x + w * .15, yb - 10 - h * .75, L, stroke="#FFFFFF", stroke_width="2", opacity=".8")
    Ln(x - w * .3, yb - 10 - h * .5, x + w * .3, yb - 10 - h * .5, L, stroke="#FFFFFF", stroke_width="2", opacity=".6")
    Ln(x - w * .3, yb - 10 - h * .28, x, yb - 10 - h * .28, L, stroke="#F5A5B3", stroke_width="2")
    R(x - 4, yb - 10, 8, 10, "#8E8FA6", 0, L)
    R(x - 16, yb - 4, 32, 5, "#8E8FA6", 2, L)


def laptop(x, yb, w=56, L=None):
    P("M%g %g L%g %g L%g %g L%g %g Z" % (x - w * .42, yb - 2, x - w * .34, yb - w * .55, x + w * .34, yb - w * .55, x + w * .42, yb - 2), "#C9CCDB", L)
    P("M%g %g L%g %g L%g %g L%g %g Z" % (x - w * .34, yb - w * .52, x - w * .3, yb - 4, x + w * .3, yb - 4, x + w * .34, yb - w * .52), "#8DBCEB", L, stroke="none")
    R(x - w * .5, yb - 3, w, 5, "#AEB2C6", 2, L)


def desk_front(x, w, F_, color="#E3B98B", dark="#C9976A", top=62):
    # front-elevation desk in FRONT layer; F_=floor y
    R(x, F_ - top, w, top - 8, color, 3, F)
    R(x - 6, F_ - top - 8, w + 12, 10, dark if color != "#4B3E49" else "#5C4C58", 4, F)
    R(x + w * .1, F_ - top + 8, w * .35, top - 26, dark, 3, F, opacity=".55")
    R(x + w * .55, F_ - top + 8, w * .35, top - 26, dark, 3, F, opacity=".55")
    B_ = [(x + w * .275, F_ - top + 24), (x + w * .725, F_ - top + 24)]
    for bx, by in B_:
        R(bx - 7, by - 3, 14, 4, "#FFF6E6", 2, F, stroke_width=1.6)


def chair_back(x, yb, h=90, color="#3F3846", L=None):
    R(x - 22, yb - h, 44, h * .62, color, 12, L)
    Ln(x, yb - h * .38, x, yb - 12, L, stroke_width=4)
    E(x, yb - 8, 24, 5, "#8E8FA6", L)


def sofa(x, yb, w, h=66, color="#9091AB", dark="#787A97", L=None, cushion=None):
    R(x + 6, yb - h, w - 12, h * .72, color, 12, L)
    R(x - 2, yb - h * .62, 22, h * .62, dark, 9, L)
    R(x + w - 20, yb - h * .62, 22, h * .62, dark, 9, L)
    R(x + 14, yb - h * .45, w - 28, h * .4, color, 8, L)
    n = 2 if w < 150 else 3
    cw = (w - 36) / n
    for i in range(1, n):
        Ln(x + 18 + cw * i, yb - h * .43, x + 18 + cw * i, yb - h * .08, L, stroke_width=1.6)
    if cushion:
        P("M%g %g L%g %g L%g %g L%g %g Z" % (x + 26, yb - h * .5, x + 48, yb - h * .52, x + 50, yb - h * .25, x + 28, yb - h * .23), cushion, L)
    R(x + 8, yb - 8, 10, 8, dark, 2, L)
    R(x + w - 18, yb - 8, 10, 8, dark, 2, L)


def beanbag(x, yb, w=96, h=70, L=None, color="#8B8A9E", paw="#C9C7D8"):
    P("M%g %g C%g %g %g %g %g %g C%g %g %g %g %g %g Z" % (x, yb, x - 6, yb - h * .6, x + w * .2, yb - h * 1.05, x + w * .5, yb - h, x + w * .85, yb - h * .98, x + w + 6, yb - h * .5, x + w, yb), color, L)
    P("M%g %g C%g %g %g %g %g %g" % (x + 10, yb - h * .45, x + w * .3, yb - h * .75, x + w * .7, yb - h * .75, x + w - 10, yb - h * .45), "none", L, stroke_width="2")
    # paw
    cx, cy = x + w * .5, yb - h * .3
    (L if L is not None else B).append('<g fill="%s" stroke="none">' % paw)
    for dx, dy in [(-12, -8), (-4, -13), (6, -13), (14, -8)]:
        (L if L is not None else B).append('<ellipse cx="%g" cy="%g" rx="3.2" ry="4"/>' % (cx + dx, cy + dy))
    (L if L is not None else B).append('<ellipse cx="%g" cy="%g" rx="9" ry="7"/></g>' % (cx + 1, cy + 2))


def globe(x, yb, r=20, L=None):
    Ln(x, yb, x, yb - r - 6, L, stroke_width=3)
    R(x - 10, yb - 4, 20, 4, "#8E7C98", 2, L)
    (L if L is not None else B).append('<circle cx="%g" cy="%g" r="%g" fill="#6FA8E0"/>' % (x, yb - r - 8, r))
    P("M%g %g q8 -6 14 2 q4 8 -6 12 q-8 -2 -8 -14z" % (x - 12, yb - r - 4), "#8FCB8A", L, stroke_width="1.6")
    P("M%g %g q8 -4 12 4 q-4 8 -10 4z" % (x + 2, yb - r - 14), "#8FCB8A", L, stroke_width="1.6")


def clock(x, y, r=17, L=None):
    (L if L is not None else B).append('<circle cx="%g" cy="%g" r="%g" fill="#FFFDF7"/>' % (x, y, r))
    Ln(x, y, x, y - r * .6, L, stroke_width=2)
    Ln(x, y, x + r * .45, y + r * .2, L, stroke_width=2)


def ceiling_light(x, y, L=None):
    Ln(x, y, x, y + 16, L, stroke_width=1.6)
    P("M%g %g L%g %g L%g %g L%g %g Z" % (x - 14, y + 26, x + 14, y + 26, x + 8, y + 16, x - 8, y + 16), "#FFF1C4", L)


def string_lights(x1, x2, y, n=9, sag=16, L=None):
    pts = []
    d = "M%g %g Q%g %g %g %g" % (x1, y, (x1 + x2) / 2, y + sag * 2, x2, y)
    P(d, "none", L, stroke_width="1.8")
    for i in range(1, n):
        t = i / n
        px = x1 + (x2 - x1) * t
        py = y + 4 * sag * t * (1 - t)
        (L if L is not None else B).append('<circle cx="%g" cy="%g" r="4.2" fill="%s"/>' % (px, py + 5, ["#FFE08A", "#FFC5D0", "#FFF3B8"][i % 3]))


def deadline_board(x, y, w, h, L=None):
    R(x, y, w, h, "#FFFFFF", 6, L)
    R(x + 4, y + 4, w - 8, h - 8, "#F8F7FD", 4, L, stroke="none")
    T(x + 12, y + 24, "Deadline", 17, OUT, L, anchor="start")
    for i in range(3):
        Ln(x + 12, y + 40 + i * 14, x + w * .5, y + 40 + i * 14, L, stroke_width="1.6", opacity=".6")
    for i, c in enumerate(["#FFD27E", "#F5A5B3", "#9FD8B8"]):
        R(x + w - 62 + (i % 2) * 28, y + 34 + (i // 2) * 28, 22, 22, c, 3, L, stroke_width="1.8")
    R(x + 6, y + h - 4, w - 12, 5, "#C9CCDB", 2, L)


def sign_board(x, y, w, h, txt, L=None, fill="#2F2B3A", size=15, color="#FFFFFF"):
    R(x, y, w, h, fill, 5, L)
    T(x + w / 2, y + h / 2 + size * .32, txt, size, color, L)
