"""The prop room: everyday objects for story slides, in flat brand colors.

Every prop is drawn around (0, 0), the middle of its foot, and grows upwards. Use place() to put it
somewhere: place(box(), 975) stands a box on the floor at x = 975. The size of each prop, in pixels at
scale 1, is in its first line. To draw a new one, start from two or three shapes and stop early.
"""
import math
import random

from kit import (DARK_GREEN, DARK_STEEL, DARK_TAN, GREEN, INK, LAVENDER, MID_TAN, NAVY, PALE_TAN, PINK, SLATE, STEEL, TAN,
                 WHITE, circle, ellipse, line, number, path, place, polygon, rect, tag)


# ---------------------------------------------------------------- doors

def door(open=False, leaf=STEEL, panels=DARK_STEEL):
    """448 x 678. An open leaf swings towards us, so draw an open door in front of the floor."""
    frame = rect(-224, -678, 448, 678, TAN, 6)
    if not open:
        return ''.join([frame, rect(-190, -644, 380, 644, leaf), rect(-140, -594, 280, 226, panels),
                        rect(-140, -298, 280, 248, panels), circle(152, -334, 17, NAVY)])
    return ''.join([frame, rect(-190, -644, 380, 644, PINK), rect(-120, -564, 240, 468, WHITE),
                    polygon([(-190, 0), (190, 0), (120, -96.5), (-120, -96.5)], WHITE),
                    polygon([(190, -644), (340, -702), (340, 62), (190, 0)], leaf),
                    polygon([(216, -600), (314, -630), (314, -394), (216, -392)], panels),
                    polygon([(216, -334), (314, -330), (314, -6), (216, -44)], panels), circle(318, -360, 12, NAVY)])


def doormat(width=452):
    """width x 84, lying on the floor in front of a door."""
    fringe = [line([(side * (width / 2 + 32 * t), 16 + 84 * t), (side * (width / 2 + 12 + 32 * t), 16 + 84 * t)], DARK_TAN, 4)
              for t in (.1, .3, .5, .7, .9) for side in (-1, 1)]
    half = width / 2
    return polygon([(-half, 16), (half, 16), (half + 32, 100), (-half - 32, 100)], TAN) + ''.join(fringe)


def doors_in_a_row():
    """666 x 706. Three open doors, one behind the other. The first leaf stands in front of the floor."""
    def corners(scale):
        return -262 * scale, -230 - 430 * scale, 262 * scale, -230 + 230 * scale

    doors = [(1, NAVY, PINK, GREEN, WHITE), (.62, DARK_TAN, WHITE, TAN, NAVY), (.385, NAVY, GREEN, STEEL, NAVY)]
    shapes = []
    for i, (s, frame, inside, leaf, knob) in enumerate(doors):
        (left, top, right, foot), edge, out = corners(s), 34 * s, 140 * s
        shapes += [rect(left, top, right - left, foot - top, frame, 8 * s),
                   rect(left + edge, top + edge, right - left - 2 * edge, foot - top - edge, inside)]
        if i + 1 < len(doors):  # the way to the next door
            next_left, _, next_right, next_foot = corners(doors[i + 1][0])
            shapes.append(polygon([(left + edge, foot), (right - edge, foot), (next_right, next_foot), (next_left, next_foot)], TAN))
        hinge = right - edge
        shapes += [polygon([(hinge, top + edge), (hinge + out, top + edge - 46 * s), (hinge + out, foot + 58 * s), (hinge, foot)], leaf),
                   circle(hinge + out - 26 * s, -230 + 30 * s, 13 * s, knob)]
    return ''.join(shapes)


# ---------------------------------------------------------------- the office

def box(width=410, height=330, flap=60):
    """410 x 330. An open cardboard box: draw what sticks out of it first."""
    half = width / 2
    flaps = [polygon([(side * half, -height), (side * (half + flap * .9), -height + flap * .72),
                      (side * (half * .96 + flap * .9), -height + flap * .95), (side * half * .96, -height + 12)], MID_TAN)
             for side in (-1, 1)]
    return ''.join([*flaps, rect(-half, -height, width, height, TAN), rect(-half, -height, width, 14, MID_TAN),
                    rect(-24, -height + 14, 48, height * .17, PALE_TAN)])


def plant():
    """200 x 215. Leaves only: stand it in a box or a pot."""
    leaves = [(-58, 150, GREEN), (-30, 190, DARK_GREEN), (0, 215, GREEN), (28, 190, DARK_GREEN), (56, 150, GREEN)]
    return ''.join(ellipse(0, -size * .55, 24, size * .5, color, transform=f'rotate({turn})') for turn, size, color in leaves)


def picture(width=150, height=190):
    """150 x 190. A framed picture."""
    x, y = -width / 2, -height
    return ''.join([rect(x, y, width, height, NAVY, 6), rect(x + 12, y + 12, width - 24, height - 24, PINK),
                    circle(x + width * .68, y + height * .36, height * .12, DARK_TAN),
                    polygon([(x + 12, -12), (x + width * .42, y + height * .42), (x + width * .8, -12)], DARK_TAN)])


def lamp(color=NAVY):
    """170 x 262. A desk lamp that lights what stands on its left."""
    return ''.join([line([(0, 0), (-40, -130), (50, -220)], color, 14), circle(-40, -130, 14, color), circle(34, -160, 20, PALE_TAN),
                    polygon([(18, -262), (86, -206), (112, -112), (-58, -222)], color)])


def mug():
    """110 x 110."""
    return path('M26 -92h18a24 24 0 0 1 0 48h-18', stroke=NAVY, stroke_width=11) + rect(-40, -110, 68, 110, NAVY, 8)


def laptop():
    """528 x 284. Its screen is 384 x 222: put words on it."""
    return (rect(-210, -284, 420, 262, NAVY, 20) + rect(-192, -266, 384, 222, WHITE, 6) +
            polygon([(-244, -24), (244, -24), (264, 0), (-264, 0)], TAN))


def table(width=1000):
    """1000 x 368. The top alone: give it legs, or one leg too few."""
    return rect(-width / 2, -368, width, 42, NAVY, 8)


def torn_leg(width=240):
    """240 x 164, hanging under the table and too short to reach the floor."""
    teeth = ''.join(f'L{width / 2 - 24 * i:g} {-140 if i % 2 else -164}' for i in range(1, width // 24 + 1))
    return path(f'M{-width / 2:g} -328H{width / 2:g}V-164{teeth}Z', NAVY)


def badge(color=NAVY):
    """412 x 776. It hangs from the top of the slide: place(badge(), x, 0)."""
    return ''.join([polygon([(-150, 0), (-112, 0), (16, 190), (-16, 190)], color),
                    polygon([(150, 0), (112, 0), (-16, 190), (16, 190)], color, opacity='.82'), rect(-20, 176, 40, 52, SLATE, 8),
                    rect(-206, 204, 412, 572, WHITE, 26), path('M-206 326V230a26 26 0 0 1 26 -26H180a26 26 0 0 1 26 26V326Z', color),
                    rect(-34, 220, 68, 14, PINK, 7)])


# ---------------------------------------------------------------- costumes for the ball, around its center

def cap(radius):
    """A graduation cap for a ball of this radius: place(cap(48), x, y) with the center of the ball."""
    r = radius
    return ''.join([path(f'M{-r * .62:g} {-r * .78:g}V{-r * .42:g}Q0 {-r * .14:g} {r * .62:g} {-r * .42:g}V{-r * .78:g}Z', NAVY),
                    polygon([(0, -r * 1.42), (r * 1.18, -r * .94), (0, -r * .46), (-r * 1.18, -r * .94)], NAVY),
                    line([(0, -r * .94), (r * .92, -r * .78), (r * .92, -r * .3)], TAN, 6), circle(r * .92, -r * .26, r * .1, TAN)])


def tie(radius):
    """A tie for a ball of this radius."""
    r = radius
    return (polygon([(-r * .17, r * .02), (r * .17, r * .02), (r * .1, r * .26), (-r * .1, r * .26)], NAVY) +
            polygon([(-r * .1, r * .26), (r * .1, r * .26), (r * .24, r * .96), (0, r * 1.2), (-r * .24, r * .96)], NAVY))


# ---------------------------------------------------------------- places

def building():
    """548 x 406. A school, an office or a bank. Its sign is 488 x 92, with its top at -406."""
    windows = [rect(-226 + 80 * column, -224 + 104 * row, 52, 64, STEEL)
               for row in range(2) for column in range(6) if not (row and column in (2, 3))]
    return ''.join([rect(-274, -282, 548, 26, NAVY), rect(-260, -260, 520, 260, WHITE), *windows, rect(-62, -130, 124, 130, NAVY),
                    rect(-3, -130, 6, 130, WHITE), rect(-200, -320, 10, 42, NAVY), rect(190, -320, 10, 42, NAVY),
                    rect(-244, -406, 488, 92, WHITE, 8)])


def pine(height=300, color=NAVY):
    """height x half of it."""
    h, w = height, height * .52
    tiers = [(1, .60, .34), (.80, .34, .44), (.58, .10, .54)]
    return (rect(-max(6, w * .06), -h * .16, max(12, w * .12), h * .16 + 1, color) +
            ''.join(polygon([(0, -h * top), (w * side, -h * foot), (-w * side, -h * foot)], color) for top, foot, side in tiers))


def tree(height=230, radius=84, color=GREEN, trunk=DARK_TAN):
    """A round tree."""
    return rect(-radius * .13, -height + radius, radius * .26, height - radius + 1, trunk) + circle(0, -height + radius, radius, color)


def tall_tree(height=330, color=GREEN, trunk=DARK_TAN):
    """An oval tree."""
    return (rect(-height * .035, -height * .4, height * .07, height * .4 + 1, trunk) +
            ellipse(0, -height * .6, height * .27, height * .4, color))


def signpost(width=424, height=424, post=240):
    """424 x 664. A board on a post, for a QR code or a few words. The board is on top, its corners rounded."""
    return rect(-20, -post - 40, 40, post + 40, TAN) + rect(-width / 2, -post - height, width, height, WHITE, 18)


HOUSE_COLORS = [(NAVY, PINK), (TAN, NAVY), (DARK_TAN, PINK), (STEEL, NAVY), (NAVY, TAN), (PINK, NAVY), (TAN, DARK_TAN)]


def house(kind=0, wall=NAVY, detail=PINK):
    """46 wide. Five kinds, 0 to 4: a cottage, a block, a dome, a workshop and a tower."""
    door_ = rect(-6, -22, 12, 22, detail)
    if kind == 0:
        return rect(-23, -44, 46, 44, wall) + polygon([(-27, -44), (0, -74), (27, -44)], detail) + door_
    if kind == 1:
        return rect(-19, -70, 38, 70, wall) + ''.join(rect(x, y, 9, 11, detail) for y in (-60, -40) for x in (-13, 4)) + door_
    if kind == 2:
        return rect(-23, -40, 46, 40, wall) + path('M-23 -40A23 23 0 0 1 23 -40Z', detail) + door_
    if kind == 3:
        return (rect(-23, -52, 46, 52, wall) + polygon([(-23, -52), (-23, -78), (23, -52)], detail) +
                rect(-15, -42, 11, 13, detail) + rect(4, -42, 11, 13, detail) + door_)
    return rect(-13, -60, 26, 60, wall) + polygon([(-17, -60), (0, -86), (17, -60)], detail) + circle(0, -42, 6, detail) + door_


def town(count, width=1664, per_row=30, row_height=101, seed=11):
    """Exactly count houses, on terraces. The top row holds the rest and stands on the right, clear of the title."""
    dice, shapes, last = random.Random(seed), [], None
    pitch, rows = width / per_row, math.ceil(count / per_row)
    for i in range(count):
        row, column = divmod(i, per_row)
        in_row = min(per_row, count - row * per_row)
        if row and not column:
            shapes.append(rect(width / 2 - pitch * in_row - 6, -row * row_height, pitch * in_row + 6, 7, GREEN))
        last = dice.choice([colors for colors in HOUSE_COLORS if colors != last])
        kind = dice.choices(range(5), [4, 3, 1.4, 2.2, 1.4])[0]
        shapes.append(place(house(kind, *last), width / 2 - pitch * (in_row - column - .5), -row * row_height, pitch / 47.6))
    return ''.join(shapes)


# ---------------------------------------------------------------- work

def coin(radius=184):
    """368 x 368."""
    return circle(0, -radius, radius, NAVY) + circle(0, -radius, radius * .87, 'none', stroke=PINK, stroke_width=5, stroke_dasharray='3 13')


def paper(width=328, height=388, bars=(60, 96, 74, 120)):
    """328 x 388. A sheet with a folded corner and a small chart."""
    half, fold = width / 2, 72
    colors = [TAN, GREEN, DARK_TAN, NAVY]
    chart = [rect(-half + 44 + 64 * i, -34 - bar, 44, bar, colors[i % 4]) for i, bar in enumerate(bars)]
    edge = dict(stroke=NAVY, stroke_width=10, stroke_linejoin='round')
    return ''.join([polygon([(-half, -height), (half - fold, -height), (half, -height + fold), (half, 0), (-half, 0)], WHITE, **edge),
                    polygon([(half - fold, -height), (half - fold, -height + fold), (half, -height + fold)], PINK, **edge), *chart])


def toolbox():
    """480 x 470. The front of the box is 480 x 180: put words on it."""
    wrench = path('M-16 0V-190A54 54 0 0 1 -34 -282V-226L0 -206L34 -226V-282A54 54 0 0 1 16 -190V0Z', NAVY)
    ruler = rect(-33, -260, 66, 260, TAN) + ''.join(rect(-33, -240 + 30 * i, 26 if i % 2 else 40, 6, DARK_TAN) for i in range(8))
    return ''.join([place(wrench, -110, -200, .95, -10), place(ruler, 30, -180, 1, 9), rect(120, -370, 30, 120, DARK_TAN, 8),
                    rect(129, -250, 12, 70, NAVY), rect(-240, -222, 480, 222, GREEN, 10), rect(-240, -222, 480, 40, DARK_GREEN, 10),
                    rect(-34, -206, 68, 46, TAN, 6)])


def container(width=516, height=158, color=STEEL):
    """516 x 158. Load it on the ship, or hang it from the crane, and write on it what was delivered."""
    x, y = -width / 2, -height
    ribs = [(x, y, width, 9), (x, -9, width, 9), (x, y, 10, height), (-x - 10, y, 10, height)]
    return rect(x, y, width, height, color) + ''.join(rect(*rib, NAVY, opacity='.22') for rib in ribs)


def ship():
    """1402 x 620, floating with its foot under the water line. The deck is at -184, clear from -461 to 701."""
    smoke = [circle(-577, -468, 20, WHITE), circle(-613, -518, 30, WHITE), circle(-661, -578, 42, WHITE)]
    windows = [rect(-621 + 56 * i, -300, 38, 44, NAVY) for i in range(3)]
    return ''.join([*smoke, rect(-559, -426, 64, 92, NAVY), rect(-559, -406, 64, 22, GREEN), rect(-643, -334, 200, 164, WHITE),
                    rect(-661, -348, 236, 20, NAVY, 4), *windows,
                    path('M-689 -176H689Q667 -60 599 60H-597Q-663 -40 -689 -176Z', GREEN), rect(-701, -184, 1402, 20, NAVY, 6)])


def waves(width=1920, color=NAVY):
    """A row of small waves: the floor becomes the sea."""
    return path(f'M{-width / 2:g} 2' + 'q24 -30 48 0' * (width // 48) + 'Z', color)


def crane(load=''):
    """520 x 690. A dock crane: its tower stands at (0, 0) and the hook hangs at -207. load hangs with its top at -362."""
    bars = [line([(-445 + 48 * i, -604), (-421 + 48 * i, -626)], WHITE, 4) for i in range(9)]
    return ''.join([rect(-17, -644, 34, 650, NAVY), line([(0, -690), (0, -640)], NAVY, 16), line([(0, -688), (-439, -620)], NAVY, 6),
                    rect(-469, -628, 500, 26, NAVY, 4), *bars, rect(-255, -608, 68, 24, DARK_TAN, 4),
                    line([(-221, -588), (-375, -362)], NAVY, 5), line([(-221, -588), (-39, -362)], NAVY, 5), load])


def ticket(width=74, height=92):
    """74 x 92. A small printed ticket, a unit, a receipt."""
    x, y = -width / 2, -height
    return ''.join([rect(x, y, width, height, WHITE, 6), rect(x + 12, y + 16, width - 24, 7, NAVY),
                    rect(x + 12, y + 32, width - 36, 7, STEEL), circle(-x - 22, -24, 12, GREEN)])


def vending_machine(sold=(2, 1)):
    """492 x 712. Nine tickets behind the glass, except the one sold (row, column), which lies in the tray."""
    shelves = [rect(-78, -482 + 130 * row, 296, 8, TAN) for row in range(3)]
    stock = [place(ticket(), -19 + 90 * column, -486 + 130 * row) for row in range(3) for column in range(3) if (row, column) != sold]
    keys = [circle(-198 + 38 * column, -490 + 34 * row, 11, STEEL) for row in range(3) for column in range(3)]
    return ''.join([rect(-246, -712, 492, 712, NAVY, 22), rect(-78, -600, 296, 398, PINK, 12), *stock, *shelves,
                    rect(-218, -600, 116, 72, WHITE, 8), *keys, rect(-198, -374, 76, 92, TAN, 10), rect(-165, -358, 10, 60, NAVY, 5),
                    rect(-218, -166, 436, 122, INK, 12), place(ticket(86, 104), -151, -52, 1, -14), rect(-218, -166, 436, 22, DARK_TAN, 8)])


def wheel(radius=125):
    """A bicycle wheel, standing on the floor."""
    y, reach = -radius - 9, radius - 8
    spokes = []
    for degrees in range(12, 180, 30):
        dx, dy = math.cos(math.radians(degrees)) * reach, math.sin(math.radians(degrees)) * reach
        spokes.append(line([(-dx, y - dy), (dx, y + dy)], STEEL, 4))
    return circle(0, y, radius, 'none', stroke=NAVY, stroke_width=18) + ''.join(spokes) + circle(0, y, 15, NAVY)


def tandem():
    """960 x 460. A bicycle for two. The saddles are at (-208, -384) and (32, -384): sit a rider on each."""
    back, front, pedals = (-346, -134), (346, -134), [(-156, -124), (84, -124)]
    seats, head, fork = [(-200, -320), (40, -320)], (254, -340), (272, -274)
    tubes = [(back, pedals[0]), (back, seats[0]), (seats[0], pedals[0]), seats, (seats[1], pedals[1]), pedals, (seats[1], head),
             (pedals[1], fork), (seats[0], pedals[1]), ((244, -378), head, fork, front)]
    shapes = [place(wheel(), back[0], 0), place(wheel(), front[0], 0), *(line(tube, DARK_TAN, 18) for tube in tubes)]
    shapes += [line([seats[0], (-210, -366)], DARK_TAN, 14), line([seats[1], (30, -366)], DARK_TAN, 14)]
    shapes += [line([(244, -378), (238, -430), (300, -448)], NAVY, 16), line([(32, -342), (-40, -370), (-96, -366)], NAVY, 14)]
    shapes += [rect(-264, -384, 112, 22, NAVY, 11), rect(-24, -384, 112, 22, NAVY, 11)]
    for x, y in pedals:
        shapes += [circle(x, y, 34, 'none', stroke=NAVY, stroke_width=10), line([(x - 22, y + 44), (x + 22, y - 44)], NAVY, 10),
                   line([(x - 46, y + 46), (x - 4, y + 46)], NAVY, 10), line([(x + 4, y - 46), (x + 46, y - 46)], NAVY, 10)]
    return ''.join(shapes)


# ---------------------------------------------------------------- people

def portrait(size=214, sky=STEEL, skin=TAN, shirt=NAVY):
    """A stand-in for a photo. In a real deck, use the photo of the person, in a circle of the same size."""
    r = size / 2 - 9
    shoulders = (f'M{-r * .88:.1f} {r * .47:.1f}C{-r * .8:.1f} {r * .2:.1f} {-r * .4:.1f} {r * .2:.1f} 0 {r * .2:.1f}'
                 f'S{r * .8:.1f} {r * .2:.1f} {r * .88:.1f} {r * .47:.1f}A{r:.1f} {r:.1f} 0 0 1 {-r * .88:.1f} {r * .47:.1f}Z')
    face = circle(0, 0, r + 9, WHITE) + circle(0, 0, r, sky) + path(shoulders, shirt) + circle(0, -r * .2, r * .36, skin)
    return tag('g', face, transform=f'translate(0 {-size / 2:g})')


# ---------------------------------------------------------------- patterns

def tile(kind, size=124):
    """One of 105 square patterns, for a wall of results. Drawn from its top left corner."""
    palette = [(NAVY, PINK, TAN), (PINK, NAVY, DARK_TAN), (TAN, NAVY, WHITE), (WHITE, NAVY, GREEN), (NAVY, WHITE, PINK),
               (LAVENDER, DARK_TAN, NAVY), (DARK_TAN, PINK, NAVY)]
    (paper_, ink, dot), s, h, q = palette[kind % 7], size, size / 2, size / 4
    n = number
    motifs = [
        lambda: [path(f'M0 0H{n(s)}A{n(s)} {n(s)} 0 0 1 0 {n(s)}Z', ink), circle(q, q, q * .55, dot)],
        lambda: [circle(h, h, h * .78, ink), circle(h, h, h * .42, dot)],
        lambda: [polygon([(0, s), (h, 0), (s, s)], ink), polygon([(q, s), (h, h), (s - q, s)], dot)],
        lambda: [rect(i * s / 5, 0, s / 10, s, ink) for i in range(5)] + [circle(h, h, q, dot)],
        lambda: [path(f'M0 {n(h)}A{n(h)} {n(h)} 0 0 1 {n(s)} {n(h)}Z', ink), path(f'M0 {n(h)}A{n(h)} {n(h)} 0 0 0 {n(s)} {n(h)}Z', dot)],
        lambda: [rect(0, 0, h, h, ink), rect(h, h, h, h, ink), circle(h + q, q, q * .6, dot), circle(q, h + q, q * .6, dot)],
        lambda: [path(f'M0 0A{n(h)} {n(h)} 0 0 1 0 {n(s)}Z', ink), path(f'M{n(s)} 0A{n(h)} {n(h)} 0 0 0 {n(s)} {n(s)}Z', dot)],
        lambda: [circle(q + i * h, q + j * h, q * .62, ink if (i + j) % 2 else dot) for i in (0, 1) for j in (0, 1)],
        lambda: [polygon([(h, 0), (s, h), (h, s), (0, h)], ink), circle(h, h, q * .7, dot)],
        lambda: [path(f'M0 {n(s)}V0A{n(s)} {n(s)} 0 0 1 {n(s)} {n(s)}Z', ink), path(f'M0 {n(s)}V{n(h)}A{n(h)} {n(h)} 0 0 1 {n(h)} {n(s)}Z', dot)],
        lambda: [rect(0, i * s / 4, s, s / 8, ink) for i in range(4)] + [polygon([(q, s), (h, q), (s - q, s)], dot)],
        lambda: [circle(h, h * .8, h * .5, ink), path(f'M{n(q * .4)} {n(s)}A{n(h * .8)} {n(h * .7)} 0 0 1 {n(s - q * .4)} {n(s)}Z', ink),
                 circle(h * .8, h * .75, s * .05, paper_), circle(h * 1.2, h * .75, s * .05, paper_)],
        lambda: [polygon([(0, 0), (s, 0), (0, s)], ink), circle(s - q, s - q, q * .62, dot)],
        lambda: [rect(q, q, h, h, ink), rect(q * 1.5, q * 1.5, q, q, dot)],
        lambda: [path(f'M{n(h)} 0A{n(h)} {n(h)} 0 0 1 {n(h)} {n(s)}Z', ink), path(f'M{n(h)} 0A{n(h)} {n(h)} 0 0 0 {n(h)} {n(s)}Z', dot)],
    ]
    return rect(-.5, -.5, s + 1, s + 1, paper_) + ''.join(motifs[kind % 15]())


def wall(count, columns=5, size=124, seed=4):
    """Exactly count tiles, all different, standing on the floor. The ball hides in one of them."""
    kinds = random.Random(seed).sample(range(105), count)
    rows, hidden = math.ceil(count / columns), count // 2 - columns // 2
    shapes = []
    for i, kind in enumerate(kinds):
        x, y = (i % columns - columns / 2) * size, (i // columns - rows) * size
        shapes.append(place(tile(kind, size), x, y) if i != hidden else
                      rect(x, y, size, size, WHITE) + circle(x + size / 2, y + size / 2, size * .37, GREEN))
    return ''.join(shapes)


# ---------------------------------------------------------------- pixels, for the video game slide

GAMEPAD = ['....tttttttttttt....', '..tttttttttttttttt..', '.tttttttttttttttttt.', 'ttttnnttttttttnntttt', 'ttttnnttttttttnntttt',
           'ttnnnnnnttttnnttnntt', 'ttnnnnnnttttnnttnntt', 'ttttnnttttttttnntttt', 'ttttnnttttttttnntttt', 'tttttttttttttttttttt',
           'ttttttt......ttttttt', 'tttttt........tttttt', '.tttt..........tttt.']
COMPUTER = ['..wwwwwwwwwwwwwwww..', '..wppppppppppppppw..', '..wppppppppppppppw..', '..wppppppppppppppw..', '..wgggppgggppgggpw..',
            '..wgpggggpggggpgpw..', '..wgggppgggppgggpw..', '..wppppppppppppppw..', '..wppppppppppppppw..', '..wwwwwwwwwwwwwwww..',
            '.tttttttttttttttttt.', 'tttttttttttttttttttt']
PIXEL_BALL = ['...ggg...', '..ggggg..', '.gwwgggg.', 'ggwgggggg', 'ggggggggg', 'ggggggggg', '.ggggggg.', '..ggggg..', '...ggg...']
CLOUD = ['..cccc......', '.cccccccc...', 'cccccccccccc']


def sprite(rows, unit, **colors):
    """Pixel art from rows of letters: sprite(CLOUD, 16, c=SOFT_NAVY). Drawn from its top left corner."""
    runs = {}
    for y, row in enumerate(rows):
        x = 0
        while x < len(row):
            end = x
            while end < len(row) and row[end] == row[x]:
                end += 1
            if row[x] in colors:
                runs.setdefault(colors[row[x]], []).append(f'M{x * unit} {y * unit}h{(end - x) * unit}v{unit}h{(x - end) * unit}z')
            x = end
    return ''.join(path(''.join(squares), color) for color, squares in runs.items())


def pixel_frame(width, height, unit=16, color=GREEN):
    """The frame around the selected option, with stepped corners. Drawn from its top left corner."""
    w, h, u = width, height, unit
    return path(f'M{u} 0h{w - 2 * u}v{u}h{u}v{h - 2 * u}h{-u}v{u}h{2 * u - w}v{-u}h{-u}v{2 * u - h}h{u}z'
                f'M{u} {u}v{h - 2 * u}h{w - 2 * u}v{2 * u - h}z', color, fill_rule='evenodd')
