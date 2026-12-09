import sys
sys.path.insert(0, "/home/claude/gen")
from helpers import *
import helpers as H

W, HH = 1000, 1540
FY = {4: 420, 3: 740, 2: 1060, 1: 1380}
RH = 294
XL0, XL1 = 78, 440    # left room
XR0, XR1 = 560, 922   # right room
SX0, SX1 = 440, 560   # shaft
LX = 500
DOORH = 228

WALL_A = "#FCEBDD"
WALL_B = "#F8E2D6"
FLOOR = "#EFCFAE"
FLOOR_L = "#E4BC96"
SLAB = "#EEE8F6"
GLASS = "#CBD7F2"

# ---------- backdrop ----------
B.append('<defs>'
         '<linearGradient id="gsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E4ECF8"/><stop offset=".55" stop-color="#F4EFE4"/><stop offset="1" stop-color="#F3E9D6"/></linearGradient>'
         '<linearGradient id="gday" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BFDDF6"/><stop offset="1" stop-color="#E9F4FC"/></linearGradient>'
         '<linearGradient id="gnight" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2D3270"/><stop offset="1" stop-color="#7B68B0"/></linearGradient>'
         '<linearGradient id="gmarble" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#E9E4EE"/></linearGradient>'
         '<linearGradient id="gglass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#DDE6FA" stop-opacity=".55"/><stop offset="1" stop-color="#B9C7EE" stop-opacity=".35"/></linearGradient>'
         '</defs>')
R(0, 0, W, HH, "url(#gsky)", 0, stroke="none")
for cx, cy, s in [(150, 70, 1), (840, 40, .8), (760, 170, .6)]:
    E(cx, cy, 70 * s, 22 * s, "#FFFFFF", stroke="none", opacity=".9")
    E(cx + 40 * s, cy - 14 * s, 44 * s, 22 * s, "#FFFFFF", stroke="none", opacity=".9")
    E(cx - 40 * s, cy - 8 * s, 36 * s, 18 * s, "#FFFFFF", stroke="none", opacity=".9")

G(stroke=OUT, stroke_width=SW, stroke_linejoin="round", stroke_linecap="round")

# trees at sides
def tree(x, yb, s=1):
    R(x - 7 * s, yb - 70 * s, 14 * s, 70 * s, "#B98C6A", 4)
    for dx, dy, r in [(0, -120, 46), (-34, -92, 36), (34, -92, 36), (0, -80, 40)]:
        B.append('<circle cx="%g" cy="%g" r="%g" fill="%s"/>' % (x + dx * s, yb + dy * s, r * s, "#8CCB7C" if dx <= 0 else "#79BC6E"))

tree(30, 1400, 1.0)
tree(972, 1400, 1.1)
tree(34, 1000, .6)
tree(968, 960, .7)

# ground
R(0, 1406, W, HH - 1406, "#CFE8C1", 0, stroke="none")
R(0, 1406, W, 10, "#B8DBA8", 0, stroke="none")
P("M300 1416 L700 1416 L760 1540 L240 1540 Z", "#EFE0C8", stroke="none")
for x in (230, 120, 880, 770):
    for dy in (0, 40):
        pass
# bushes
for bx in (60, 140, 860, 940):
    for dx, r in [(-20, 26), (0, 32), (20, 26)]:
        B.append('<circle cx="%g" cy="%g" r="%g" fill="#79BC6E"/>' % (bx + dx, 1480, r))
for bx in (130, 880):
    plant(bx, 1530, 80)

# ---------- building shell ----------
# roof
R(70, 100, 860, 26, SLAB, 6)
R(60, 90, 880, 14, "#DCD3EA", 6)
# rooftop sign
R(380, 40, 240, 52, "#FFFDF7", 10)
T(500, 74, "KKUMHOUSE", 28, "#3F9C7F")
P("M338 64 L360 46 L382 64 M345 62 L345 80 L375 80 L375 62", "none")
for i in range(5):
    pass
R(425, 92, 10, 10, "#DCD3EA", 0)
R(565, 92, 10, 10, "#DCD3EA", 0)
# roof plants
plant(120, 90, 70)
plant(890, 90, 70)

# floor rows
def room_bg(x0, x1, F_, wall):
    top = F_ - RH
    R(x0, top, x1 - x0, RH, wall, 0, stroke="none")
    # wainscot line / skirting
    R(x0, F_ - 34, x1 - x0, 5, "#F1D3BF", 0, stroke="none")
    # floor band
    R(x0, F_ - 30, x1 - x0, 30, FLOOR, 0, stroke="none")
    for k in range(int((x1 - x0) / 46) + 1):
        Ln(x0 + k * 46, F_ - 30, x0 + k * 46 - 8, F_, stroke=FLOOR_L, stroke_width="1.4", opacity=".7")
    Ln(x0, F_ - 30, x1, F_ - 30, stroke_width="1.6", opacity=".6")
    # ceiling strip
    R(x0, top, x1 - x0, 10, "#EFD6C7", 0, stroke="none")
    Ln(x0, top + 10, x1, top + 10, stroke_width="1.6", opacity=".5")


for fl, F_ in FY.items():
    top = F_ - RH
    # slab below
    R(70, F_, 860, 26, SLAB, 0)
    Ln(70, F_ + 8, 930, F_ + 8, stroke_width="1.4", opacity=".35")
    # shaft back
    R(SX0, top, SX1 - SX0, RH, "#E3E3F6", 0, stroke="none")
    for k in range(3):
        Ln(SX0 + 20 + k * 40, top, SX0 + 20 + k * 40, F_, stroke="#CFCFE8", stroke_width="2", opacity=".9")
    room_bg(XL0, XL1, F_, WALL_A)
    room_bg(XR0, XR1, F_, WALL_B)
    # shaft floor
    R(SX0, F_ - 8, SX1 - SX0, 8, "#D7D7EE", 0, stroke="none")

# outer walls (glass pillars)
for xx in (70, 922):
    R(xx, 126, 8, 1280, "url(#gglass)", 0)
# partitions with doorway
for fl, F_ in FY.items():
    top = F_ - RH
    for xx in (432, 560):
        R(xx, top, 8, RH - DOORH, "#FFFDF8", 0)
        R(xx, F_ - DOORH, 8, 6, "#E6DCEF", 0)
        # door frame posts
    for xx in (432, 566):
        pass
    # floor number sign above shaft
    R(SX0 + 28, top + 20, 64, 28, "#3F9C7F", 8)
    T(500, top + 40, "%dF" % fl, 18, "#FFFFFF")
    # ceiling lights
    ceiling_light(260, top + 10)
    ceiling_light(740, top + 10)

# ================= F4 left: CEO =================
F4 = FY[4]
window_(100, F4 - 230, 128, 110, night=True)
picture(250, F4 - 224, 78, 56, 2)
# sofa cream
sofa(96, F4 - 20, 118, 62, color="#F2DDB3", dark="#E2C58F", cushion="#BFE3D2")
shelf(374, F4 - 22, 56, 210, rows=4)
plant(360, F4 - 22, 66)
# desk
chair_back(282, F4 - 8, 100, "#3F3846")
laptop(250, F4 - 56, 50)
desk_front(214, 134, F4 - 8, color="#4B3E49", dark="#3A2F38", top=48)
R(296, F4 - 92, 44, 22, "#F6C86A", 3, F)
T(318, F4 - 76, "CEO", 14, "#5A3D20", F)
E(332, F4 - 62, 10, 3, "#FFFFFF", None, stroke="none")
Ln(236, F4 - 56, 236, F4 - 82, None, stroke_width="2")

# ================= F4 right: sân thượng chill =================
string_lights(572, 912, F4 - 280, 11, 14)
R(580, F4 - 236, 150, 100, "#26283C", 6)
R(586, F4 - 230, 138, 88, "url(#gday)", 3, stroke="none")
E(630, F4 - 190, 18, 8, "#FFFFFF", stroke="none")
E(660, F4 - 196, 14, 7, "#FFFFFF", stroke="none")
B.append('<circle cx="700" cy="%g" r="9" fill="#FFE59A" stroke="none"/>' % (F4 - 210))
R(640, F4 - 132, 30, 12, "#8E8FA6", 2)
R(650, F4 - 122, 10, 28, "#6A566F", 0)
# speaker
R(742, F4 - 128, 30, 66, "#3A3745", 5)
B.append('<circle cx="757" cy="%g" r="7" fill="#6A6780"/>' % (F4 - 102))
B.append('<circle cx="757" cy="%g" r="5" fill="#6A6780"/>' % (F4 - 82))
# bean bag pink
beanbag(590, F4 - 10, 96, 62, None, "#F6B7C4", "#FFE3E8")
B.append("<!--pink-->")
# BBQ
R(838, F4 - 98, 66, 38, "#33303C", 8)
R(844, F4 - 106, 54, 12, "#FFB46E", 3)
for i in range(5):
    Ln(850 + i * 10, F4 - 106, 850 + i * 10, F4 - 94, stroke="#B24A3C", stroke_width="2.5")
Ln(850, F4 - 60, 842, F4 - 30, stroke_width="3")
Ln(892, F4 - 60, 900, F4 - 30, stroke_width="3")
R(826, F4 - 156, 90, 36, "none", 0, stroke="none")
# stools
for sx in (790, 826):
    E(sx, F4 - 52, 14, 4, "#E3B98B")
    Ln(sx - 8, F4 - 49, sx - 10, F4 - 10, stroke_width="3")
    Ln(sx + 8, F4 - 49, sx + 10, F4 - 10, stroke_width="3")
plant(580, F4 - 22, 70)
plant(906, F4 - 22, 66)
sign_board(560, F4 - 262, 0, 0, "")

# ================= F3 left: kế hoạch =================
F3 = FY[3]
deadline_board(150, F3 - 250, 150, 96)
window_(98, F3 - 236, 36, 100, bars=False)
# desk
chair_back(150, F3 - 8, 90, "#3F3846")
monitor(222, F3 - 54, 50)
desk_front(92, 150, F3 - 8, color="#E8C79C", dark="#C99C6C", top=46)
R(214, F3 - 76, 14, 14, "#FFFFFF", 3)
# bookshelf
shelf(318, F3 - 22, 0, 0, rows=1) if False else None
plant(262, F3 - 22, 62)
# treadmill (profile, console on left)
tx = 330
P("M%g %g L%g %g L%g %g L%g %g Z" % (tx, F3 - 14, tx + 100, F3 - 14, tx + 98, F3 - 28, tx + 6, F3 - 28), "#4B4854")
R(tx + 4, F3 - 36, 94, 10, "#6B6877", 4)
Ln(tx + 12, F3 - 14, tx + 12, F3 - 8)
R(tx + 78, F3 - 14, 22, 6, "#3A3745", 2)
P("M%g %g L%g %g L%g %g" % (tx + 8, F3 - 34, tx - 2, F3 - 120, tx + 10, F3 - 124), "none", stroke_width="5")
R(tx - 14, F3 - 140, 36, 22, "#3A3745", 5)
R(tx - 9, F3 - 135, 26, 12, "#8DD2B8", 2, stroke="none")
# picture
picture(318, F3 - 238, 100, 60, 0)

# ================= F3 right: thư ký =================
chair_back(642, F3 - 8, 92, "#3F3846")
monitor(700, F3 - 54, 50)
desk_front(590, 128, F3 - 8, color="#E8C79C", dark="#C99C6C", top=46)
# second desk
chair_back(786, F3 - 8, 86, "#4B6BA8")
monitor(826, F3 - 66, 46)
R(754, F3 - 66, 100, 8, "#C99C6C", 3)
R(762, F3 - 58, 8, 42, "#C99C6C", 2)
R(838, F3 - 58, 8, 42, "#C99C6C", 2)
shelf(870, F3 - 22, 50, 160, rows=3)
window_(590, F3 - 236, 110, 96)
picture(740, F3 - 234, 88, 60, 1)
plant(574, F3 - 22, 64)
# stack of binders
R(760, F3 - 58 - 18, 26, 18, "#F5A5B3", 2)
R(764, F3 - 58 - 34, 22, 16, "#8DD2B8", 2)

# ================= F2 left: kinh doanh =================
F2 = FY[2]
window_(100, F2 - 234, 110, 100)
beanbag(92, F2 - 10, 100, 66, F)
# grow board
R(226, F2 - 252, 92, 84, "#FFFFFF", 6)
T(272, F2 - 228, "Grow", 15, OUT)
T(272, F2 - 212, "Together", 15, OUT)
for i, (hh, c) in enumerate([(14, "#F5A5B3"), (22, "#F6D27E"), (30, "#8DD2B8"), (40, "#9AA5E8")]):
    R(240 + i * 18, F2 - 174 - hh, 12, hh, c, 2, stroke_width=1.6)
# desk
chair_back(262, F2 - 8, 100, "#3F3846")
monitor(334, F2 - 56, 54)
desk_front(214, 138, F2 - 8, color="#E8C79C", dark="#C99C6C", top=48)
# coffee shelf
R(352, F2 - 118, 76, 88, "#C99C6C", 4)
R(358, F2 - 112, 64, 36, "#F6E5C6", 2)
R(358, F2 - 70, 64, 36, "#F6E5C6", 2)
R(378, F2 - 150, 30, 32, "#8E8FA6", 5)
R(384, F2 - 144, 18, 12, "#3E4160", 2)
R(386, F2 - 124, 14, 6, "#FFFFFF", 2)
sign_board(344, F2 - 208, 84, 28, "Coffee", None, "#2F2B3A", 16)
plant(196, F2 - 22, 70)
globe(444, F2 - 20, 0) if False else None

# ================= F2 right: phòng họp =================
R(600, F2 - 246, 170, 104, "#FFFFFF", 6)
R(608, F2 - 238, 154, 88, "#F6F9FF", 3, stroke="none")
for i, (hh, c) in enumerate([(24, "#F5A5B3"), (38, "#F6D27E"), (52, "#8DD2B8"), (66, "#9AA5E8"), (44, "#F5A5B3")]):
    R(624 + i * 26, F2 - 156 - hh, 16, hh, c, 2, stroke_width=1.6)
Ln(618, F2 - 156, 750, F2 - 156, stroke_width="2")
clock(840, F2 - 200, 20)
picture(806, F2 - 150, 90, 60, 0) if False else None
# table (front elevation)
R(640, F2 - 74, 200, 10, "#E3B98B", 5)
R(660, F2 - 64, 160, 14, "#C99C6C", 2)
R(656, F2 - 50, 10, 42, "#C99C6C", 2)
R(814, F2 - 50, 10, 42, "#C99C6C", 2)
# chairs side
for cx, flip in ((612, 1), (868, -1)):
    R(cx - 12, F2 - 78, 24, 52, "#8DA8E0", 10)
    R(cx - 16, F2 - 38, 36, 10, "#6F8AC9", 4)
    Ln(cx, F2 - 28, cx, F2 - 12, stroke_width=3)
# papers on table + laptop
R(700, F2 - 80, 28, 6, "#FFFFFF", 1)
laptop(780, F2 - 74, 44)
plant(580, F2 - 22, 64)
plant(906, F2 - 22, 70)
string_lights(572, 912, F2 - 276, 9, 10) if False else None

# ================= F1: lobby =================
F1 = FY[1]
# wall logo
P("M226 %g L250 %g L274 %g M232 %g L232 %g L268 %g L268 %g" % (F1 - 252, F1 - 274, F1 - 252, F1 - 256, F1 - 230, F1 - 230, F1 - 256), "none", stroke_width="3")
R(244, F1 - 248, 12, 18, "#F5A5B3", 2)
T(250, F1 - 208, "Kkumhouse", 28, "#4A3B52")
T(250, F1 - 188, "Together Stronger", 14, "#6A566F", weight=600)
# glass door
R(88, F1 - 200, 60, 172, "#FFFDF8", 5)
R(94, F1 - 194, 48, 160, "url(#gday)", 3)
Ln(118, F1 - 194, 118, F1 - 34)
R(130, F1 - 120, 5, 22, "#B98C6A", 2)
# counter (front)
laptop(0, 0, 0) if False else None
chair_back(300, F1 - 8, 96, "#3F3846")
R(184, F1 - 60, 238, 50, "url(#gmarble)", 20, F)
R(178, F1 - 70, 250, 14, "#FFFFFF", 7, F)
Ln(214, F1 - 30, 244, F1 - 48, F, stroke="#D6CFE0", stroke_width="1.6")
Ln(340, F1 - 22, 366, F1 - 44, F, stroke="#D6CFE0", stroke_width="1.6")
# monitor + bell + flowers on counter (front layer)
monitor(396, F1 - 70, 44, F)
P("M222 %g Q222 %g 238 %g Q254 %g 254 %g Z" % (F1 - 70, F1 - 92, F1 - 92, F1 - 92, F1 - 70), "#F6C86A", F)
R(218, F1 - 72, 40, 4, "#B98C6A", 2, F)
R(198, F1 - 86, 22, 18, "#F6F1E8", 4, F)
for dx, dy, c in [(0, -16, "#F5A5B3"), (-12, -8, "#FFE08A"), (12, -8, "#B79BE0"), (-6, -26, "#8DD2B8"), (8, -24, "#F5A5B3"), (0, -34, "#FFC5D0")]:
    F.append('<circle cx="%g" cy="%g" r="9" fill="%s"/>' % (209 + dx, F1 - 90 + dy, c))
plant(428, F1 - 22, 76)

# lobby right: sofa lounge
picture(650, F1 - 236, 120, 74, 1)
sofa(640, F1 - 20, 160, 70, "#9091AB", "#787A97", cushion="#BFE3D2")
lamp(848, F1 - 20, 170)
plant(604, F1 - 22, 70)
E(752, F1 - 12, 36, 8, "#E3B98B")
R(716, F1 - 28, 72, 10, "#E3B98B", 4)
clock(880, F1 - 232, 18)
plant(906, F1 - 22, 72)

# ----------- elevator -----------
# cab back (moves)
G(id="cabB")
R(458, F1 - 218, 84, 216, "#F2E6FA", 8)
R(464, F1 - 212, 72, 190, "#FCEBDD", 4, stroke="none")
Ln(464, F1 - 34, 536, F1 - 34, stroke_width="1.6", opacity=".5")
R(458, F1 - 218, 84, 10, "#3F9C7F", 4)
R(462, F1 - 12, 76, 10, "#CFCFE8", 3)
G(False)
# cab front glass (moves)
G(id="cabF", L=F)
R(458, F1 - 218, 84, 216, "url(#gglass)", 8, F)
R(458, F1 - 218, 84, 22, "#3F9C7F", 6, F)
T(500, F1 - 202, "KKH", 13, "#FFFFFF", F)
Ln(500, F1 - 196, 500, F1 - 2, F, stroke_width="1.6", opacity=".45")
R(468, F1 - 12, 64, 10, "#B9B9D8", 3, F)
G(False, L=F)

G(False)

out_back = "\n".join(H.B)
out_front = "\n".join(H.F)
svg_b = '<svg id="ofBack" viewBox="0 0 %d %d" preserveAspectRatio="xMidYMid meet" xmlns="http://www.w3.org/2000/svg">%s</svg>' % (W, HH, out_back)
svg_f = '<svg id="ofFront" class="of-fr" viewBox="0 0 %d %d" preserveAspectRatio="xMidYMid meet" xmlns="http://www.w3.org/2000/svg"><g stroke="%s" stroke-width="%s" stroke-linejoin="round" stroke-linecap="round">%s</g></svg>' % (W, HH, OUT, SW, out_front)
open("/home/claude/gen/back.svg", "w").write(svg_b)
open("/home/claude/gen/front.svg", "w").write(svg_f)
page = '<!doctype html><meta charset=utf8><style>body{margin:0;background:#fff}.w{position:relative;width:500px}.w svg{display:block;width:100%%;height:auto}.of-fr{position:absolute;left:0;top:0}</style><div class=w>%s%s</div>' % (svg_b, svg_f)
open("/home/claude/gen/preview.html", "w").write(page)
print(len(svg_b), len(svg_f))
