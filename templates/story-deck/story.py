"""The Aha story deck: twenty-two layouts for talks. Run it with: python3 story.py [folder]

To make your own deck, copy this folder next to itself (the logos come from ../../logos), then edit this
file: keep the pages that fit your story, replace the text in brackets, draw your own objects.
The README says how. Titles come first on each page, so a screen reader starts with them.
"""
import sys

from kit import *
from props import *

deck = Deck('Aha story deck template', '[Event], [date]')


# ================================================================ open the talk, set the scene
deck.part('Open the talk and set the scene')

talk = 112 + length('talk', 300)  # where the last giant word ends
deck.page(
    'open', 'night',
    giant('Your<br>talk', 300, name='h1'),
    logo('horizontallogo', 128, 112, 99),
    draw(talk, 0, 1920 - talk, 840, trail(arrival(talk + 74, 'enter', 1060), STEEL)),
    floor=[words('[One line: what this talk is really about]', 128, 40, 1664, 'serif')],
    front=[ball(talk + 74, motion='enter', run=1060)],
    notes='''The cover. Two or three short words stand on the floor and the ball is their full stop. The last line has no g, j, p, q or y: the floor would hide their tails.

Say who you are, then say what the ball stands for. It is you, your team or the audience, and it stays the same until the last page.''')


def step(year, text, x, y, h, click=None, dx=0, dy=0, turn=0):
    """One step of the staircase. A step with a click is only a hope: it is dashed, and it falls."""
    inside = tag('p', year, class_='year') + tag('p', text, class_='step-text')
    fall = {'--dx': dx, '--dy': dy, '--turn': f'{turn}deg'} if click else {}
    return pinned('div', inside, 'step hope move' if click else 'step', click, left=x, top=y, height=h, **fall)


deck.page(
    'plan', 'lavender',
    title('[The plan you had]'),
    title('[What happened to it]', y=200, color=DARK_TAN, click=1),
    step('[Year]', '[Should have come next]', 1164, 485, 320, click=1, dy=150, turn=7),
    step('[Year]', '[The dream at the end]', 1536, 365, 430, click=1, dx=-50, dy=190, turn=-13),
    draw(940, 200, 860, 400, trail(hops([(978, 566), (1350, 441), (1724, 321)], [70, 70]), width=6, gap=20),
         alt='The path the ball was going to take, one step after the other'),
    front=[step('[Year]', '[What you had done]', 420, 730, 142), step('[Year]', '[Where you were]', 792, 610, 262), ball(978, 72, 610)],
    notes='''A plan, and how it broke. Navy steps are real, dashed steps are hopes.

Tell the plan with confidence, as if it was going to work. (Click: the second line of the title shows and the dashed steps fall.) Keep the bad news for the click, and don't write it anywhere else on the page.''')

welcome = words('[Welcome]', 1226, 872, 452, 'quote', size=46, color=NAVY, text_align='center')
bump = [line([(1196, 690), (1160, 668)], TAN, 9), line([(1188, 740), (1146, 740)], TAN, 9), line([(1196, 790), (1160, 812)], TAN, 9)]
deck.page(
    'closed-door', 'night',
    title('[What closed<br>the door]', 112),
    words('“[The exact words you got, from the email or the message]”', 128, 424, 900, 'quote'),
    words('[Who wrote it, and when]', 128, 576, 900, 'source'),
    draw(1220, 160, 464, 680, place(door(), 1452), alt='A closed door'),
    draw(1130, 650, 90, 180, *bump, motion='late'),
    floor=[words('[What you did instead]', 128, 42, 960, 'caption')],
    front=[draw(1160, 850, 584, 94, place(doormat(), 1452)), welcome, ball(1058, motion='bump')],
    notes='''Something stopped you. The ball runs into the door and rolls back.

The real words are better than a summary: find the email. The door can take the colors of whoever closed it, a country or a rule, and the doormat can say the opposite. It comes back open later, on the page "open-door".''')

far = [place(pine(h, MAUVE), x) for x, h in ((850, 260), (960, 390), (1180, 440), (1480, 460), (1710, 430), (1910, 420))]
far += [place(tall_tree(h, MAUVE, MAUVE), x) for x, h in ((1070, 330), (1600, 400), (1830, 360))]
near = [place(pine(330), 1032), place(tree(), 1120), place(pine(380), 1688), place(tall_tree(), 1790), place(pine(290), 1880),
        place(tree(170, 66), 1640), place(pine(210, GREEN), 1916)]
deck.page(
    'place', 'pink',
    title('[Where it happened]'),
    words('[One true detail that makes people smile]', 128, 216, 1000, 'quote'),
    draw(640, 340, 1280, 500, *far, place(building(), 1390), *near, alt='A building among trees'),
    words('[Its name]', 1146, 456, 488, text_align='center'),
    draw(90, 540, 560, 300, place(laptop(), 362), alt='A laptop'),
    words('[What you did there]', 170, 618, 384, text_align='center'),
    floor=[words('[A hint, or a date]', 1130, 42, 662, 'caption')],
    front=[ball(712)],
    notes='''Where the scene happens. Change the building, the trees and the season until people who were there recognize it.

One small true detail is enough. It can be a joke at your own expense, never at the expense of the place or of someone in the room.''')

bricks = ''.join(f'M{x} 840h32v16h-32z' for x in range(0, 1920, 64))
bricks += ''.join(f'M{x} 888h48v16h-48z' for x in range(80, 1920, 448)) + ''.join(f'M{x} 872h32v16h-32z' for x in range(240, 1920, 448))
deck.page(
    'two-options', 'night',
    words('SELECT YOUR [THING]', 0, 176, 1920, 'pixel', size=64, name='h2', text_align='center'),
    draw(0, 160, 1920, 680, place(sprite(CLOUD, 20, c=SOFT_NAVY), 60, 176), place(sprite(CLOUD, 16, c=SOFT_NAVY), 1716, 226),
         place(sprite(CLOUD, 16, c=SOFT_NAVY), 470, 712), rect(216, 300, 688, 352, SOFT_NAVY), place(pixel_frame(720, 384), 1000, 284),
         place(sprite(GAMEPAD, 14, t=HAZE, n=NAVY), 424, 334), place(sprite(COMPUTER, 14, w=WHITE, p=PINK, g=GREEN, t=TAN), 1220, 342),
         rect(1348, 800, 24, 24, GREEN, opacity='.45'), alt='A game screen with two options. The second one is selected.'),
    words('COINS 000', 128, 84, 500, 'pixel', size=28),
    words('[SEASON YEAR]', 1292, 84, 500, 'pixel', size=28, text_align='right'),
    words('[THE EASY OPTION]', 216, 586, 688, 'pixel', color=HAZE, text_align='center'),
    words('[YOUR CHOICE]', 1016, 586, 688, 'pixel', text_align='center'),
    draw(1306, 676, 108, 108, place(sprite(PIXEL_BALL, 12, g=GREEN, w=WHITE), 1306, 676), motion='jump'),
    floor=(), front=[draw(0, 840, 1920, 72, path(bricks, TAN))],
    notes='''A choice between two options, as the menu of an old video game. The frame is on the one you took and the ball jumps at it.

Be fair to the option you left. The coins can count what you had at that time. This is the only page in pixels: used twice, the joke is gone.''')


# ================================================================ things that happened
deck.part('Tell what happened')

number_x, zero = 830, 648 * .62  # where the number starts, and how wide a zero is at 620 px
deck.page(
    'one-number', 'white',
    title('[The number<br>nobody expects]', w=900),
    words('“[What you wrote or said about it at the time]”', 128, 440, 640, 'quote'),
    words('[Where that comes from]', 128, 650, 640, 'source'),
    giant('100', 620, x=number_x),
    floor='[What it counts, in one line]',
    front=[ball(number_x + length('10', 620) + zero / 2 - 8, 96, FLOOR - 66, 'drop')],
    notes='''One number, as big as the room. The ball falls in its last zero.

Let people read it for two seconds before you explain it. The floor says what it counts. If the number has no zero, the ball can be its full stop, or stand next to it.''')

deck.page(
    'doors-in-a-row', 'lavender',
    title('[One person opened<br>the next door]'),
    words('“[What the first one said<br>when they introduced you]”', 128, 400, 860, 'quote'),
    words('[Name], as I remember it', 128, 560, 760, 'source'),
    floor=[words('[Who the last one still is for you]', 128, 42, 900, 'caption')],
    front=[draw(1040, 170, 800, 730, place(doors_in_a_row(), 1400), trail('M1104 806Q1290 838 1350 780T1400 640', gap=24),
                alt='Three open doors, one behind the other'),
           words('[Name 1]', 1200, 116, 400, size=44, text_align='center'), words('[Name 2]', 1250, 272, 300, size=40, text_align='center'),
           words('[Name 3]', 1300, 390, 200, size=32, text_align='center'), ball(1038)],
    leave='zoom',
    notes='''Each person led to the next. A name goes above each door, and the dotted line shows where the ball goes.

Use first names, and ask these people before you put them on a screen. The slide leaves with a zoom, as if we walked in.''')

deck.page(
    'number-and-wall', 'green',
    title('[What you<br>launched]', w=860),
    giant('30', 520, x=122),
    draw(1172, 96, 620, 744, place(wall(30), 1482), alt='A wall of 30 small tiles, all different'),
    floor='[What the 30 tiles are: one tile for each]',
    notes='''A result, with one tile for each thing it counts. wall(30) draws exactly 30 tiles, all different, and the ball hides in one of them.

Change the number and the wall together: the drawing has to be true.''')

first, second = 975, 1515  # the middle of each box
deck.page(
    'two-boxes', 'white',
    title('[How you met<br>the people you work with]'),
    draw(100, 240, 1740, 600, trail(arrival(578, 'hop')),
         place(plant(), first - 121, 550), place(picture(), first + 66, 580, 1, 9), place(lamp(), second + 85, 540, .95),
         place(mug(), second - 95, 545), place(box(), first), place(box(), second),
         place(portrait(170, PINK), first, 746), place(portrait(170, STEEL, DARK_TAN, WHITE), second, 746),
         alt='Two cardboard boxes full of office things: a plant, a picture, a mug and a lamp'),
    words('[Name]', first - 205, 762, 410, size=44, text_align='center'),
    words('[Name]', second - 205, 762, 410, size=44, text_align='center'),
    floor='[What the three of you started, and when]',
    front=[ball(578, motion='hop')],
    notes='''Two people and what they brought. Put their photos on the boxes, with photo() in place of portrait(), and let the things that say who they are stick out.

Here the boxes say that they had just left a job. Ask them before you show this. For another story, give them suitcases, tool bags or instruments.''')


def role(x, name, detail, dates):
    """The words on a badge."""
    return [words(name, x - 190, 246, 380, size=48, color=WHITE, text_align='center'),
            words(detail, x - 200, 594, 400, size=32, text_align='center'), words(dates, x - 190, 696, 380, 'source', text_align='center')]


left, right = 1134, 1586
deck.page(
    'two-badges', 'pink',
    title('[Two lives<br>at the same<br>time]', w=800),
    words('“[Why you did both]”', 128, 452, 760, 'quote'),
    draw(900, 0, 960, 790, place(badge(NAVY), left, 0), place(badge(GREEN), right, 0),
         circle(left, 470, 84, GREEN), place(cap(84), left, 470), circle(right, 470, 84, GREEN), place(tie(84), right, 470),
         alt='Two badges on lanyards. On the first the ball wears a graduation cap, on the second a tie.'),
    *role(left, '[Role one]', '[Where, or<br>what for]', '[Dates]'), *role(right, '[Role two]', '[Where, or<br>what for]', '[Dates]'),
    floor='[What one taught the other]',
    notes='''The same person in two roles. The ball gets a costume: cap() and tie() are in props.py, and a helmet, a crown or headphones take three shapes more.

The dates are the joke when they are the same on both badges.''')

leg = 1290  # the middle of the table
deck.page(
    'one-leg', 'lavender',
    title('[Everything stood<br>on one thing]'),
    words('[What you did about it, in two short sentences.]', 128, 400, 540, 'serif', click=2),
    draw(770, 280, 1040, 560, place(box(300, 142, 46), leg, 472), place(table(), leg), place(torn_leg(), leg),
         alt='A table with one leg, and the leg does not reach the floor'),
    words('[You]', leg - 150, 396, 300, size=30, text_align='center'),
    words('[The one<br>thing]', leg - 120, 540, 240, size=38, color=WHITE, text_align='center'),
    block('[First fix]', leg - 156, 700, 312, 142, GREEN, click=1),
    block('[New leg]', leg - 450, 510, 176, 332, GREEN, size=34, click=2),
    block('[New leg]', leg + 274, 510, 176, 332, GREEN, size=34, click=2),
    ball(leg, foot=330),
    floor=[words('[The lesson, in one line]', 128, 42, 1664, 'caption', click=2)],
    notes='''A risk, then the fix. The table stands on one torn leg.

Describe the risk and wait. (Click: the leg is repaired.) Say how. (Click: two more legs, and the lesson in the floor.) The title gives the problem, never the solution.''')


# ================================================================ what you do today
deck.part('Say what you do today')

now = 88 + length('Now', 720)
deck.page(
    'now', 'night',
    giant('Now', 720, x=88, leading=1),
    logo('horizontallogo', 128, 112, 99),
    floor=[words('[What you do today, in five words]', 128, 38, 1664, 'serif', size=50)],
    front=[ball(now + 130, 160, motion='drop')],
    notes='''A new chapter. One word stands on the floor and the ball lands next to it.

Say the word, then nothing for a second. Good words are short: Now, Then, So, But, Me, Us.''')

deck.page(
    'three-objects', 'lavender',
    title('[What you do, in a sentence<br>your parents would understand]', w=1660),
    draw(120, 320, 1460, 520, place(coin(), 332), place(paper(), 820), place(toolbox(), 1320),
         alt='A big coin, a sheet of paper with a chart, and a toolbox'),
    words('[First thing<br>you make]', 182, 610, 300, color=WHITE, text_align='center'),
    words('[Second<br>thing]', 696, 560, 260),
    words('[Third thing<br>you make]', 1080, 700, 480, color=WHITE, text_align='center'),
    floor=[words(f'[Logo {i + 1}]', 128 + 350 * i, 44, 260, size=36) for i in range(5)],
    front=[ball(1698)],
    notes='''What you make, as three objects that carry their own name. They are three different things at three different sizes, not three cards.

The logos are in the floor because you stand on them. White, one color, and only the ones you may show in public.''')

ripples = [path(f'M{x} {y}q20 -18 40 0q20 -18 40 0', stroke=SOFT_NAVY, stroke_width=6, stroke_linecap='round')
           for x, y in ((160, 50), (420, 90), (760, 48), (1010, 88), (1240, 52))]


def cargo(x, y, w, name, detail, status, size=40):
    """The words painted on a container whose top left corner is (x, y)."""
    return pinned('div', tag('h3', name, class_='cargo-name', style=css(font_size=size)) + tag('p', detail, class_='cargo-line') +
                  tag('p', status, class_='cargo-line'), 'cargo', left=x + 24, top=y + 16, width=w - 40)


deck.page(
    'ship', 'pink',
    title('[What you have shipped]'),
    draw(0, 140, 1920, 704, place(container(color=STEEL), 610, 664), place(container(color=TAN), 1138, 664), place(container(color=WHITE), 874, 507),
         place(ship(), 773), place(waves(), 960),
         place(crane(place(container(364, 166, LAVENDER), -207, -196)), 1869),
         alt='A cargo ship with three containers, and a fourth one still hanging from a crane'),
    cargo(616, 349, 516, '[Delivery one]', '[What it is, in five words]', '[Live since month, year]'),
    cargo(352, 506, 516, '[Delivery two]', '[What it is, in five words]', '[Live since month, year]'),
    cargo(880, 506, 516, '[Delivery three]', '[What it is, in five words]', '[Live since month, year]'),
    cargo(1480, 478, 364, '[The next one]', '[What it is]', '[In progress]', 34),
    words('[What they add up to, with a number you can prove]', 176, 728, 1200, size=40, color=WHITE, text_align='center'),
    ball(1434, 64, 656),
    floor=[draw(120, 20, 1300, 90, *ripples), draw(1560, -78, 360, 318, rect(1560, -54, 360, 294, SLATE), *(rect(x, -78, 30, 26, SLATE) for x in (1600, 1700))),
           words('[Next one out]', 1596, 42, 300, 'caption', size=38)],
    notes='''What is delivered is on the ship. What is still being built hangs from the crane, so nobody can say you oversold.

Write on each container what it is and since when it is live. The floor is the sea on this page, and the ball is the captain.''')

deck.page(
    'machine', 'pink',
    title('[It works like<br>a vending<br>machine]', w=900),
    words('[What is slow or risky today, in one sentence.]', 128, 486, 460, 'serif'),
    draw(1300, 128, 492, 712, place(vending_machine(), 1546), alt='A vending machine. One ticket has just dropped into the tray.'),
    words('[What it sells]', 1300, 158, 492, size=46, color=WHITE, text_align='center'),
    words('[Price]', 1328, 262, 116, size=28, text_align='center'),
    words('[What goes in]', 640, 484, 440, size=44, text_align='right'),
    words('[What comes out,<br>and how fast]', 640, 684, 550, size=44, text_align='right'),
    draw(1090, 490, 90, 44, arrow(1100, 1168, 512)),
    block('€', 1184, 464, 96, 96, WHITE, NAVY, round=48, size=50, border=f'8px solid {NAVY}'),
    draw(1200, 714, 96, 44, arrow(1290, 1206, 736)),
    floor='[Where it stands today, honestly]',
    notes='''How something works, with a machine that everybody has used. One thing goes in, another comes out, in the same second.

First say what is painful today, then the picture. Look for a machine that works like yours: a coat check, a lift, a post office, a jukebox.''')

deck.page(
    'town', 'white',
    title('[137 projects stand on<br>what you built]'),
    draw(110, 320, 1700, 520, place(town(137), 960), alt='137 small houses, one for each project'),
    floor=[words('[What is under them: the thing you built]', 128, 30, 1664, 'caption'),
           words('[How you counted, and when]', 128, 92, 1400, 'small', color=INK)],
    ground='grass',
    notes='''A count that people can see. town(137) draws exactly 137 houses, so change the number in the code and in the title together.

The green floor is the thing you made, and everybody stands on it. For another subject, draw boats, trees, tents or people. Say how you counted.''')

stops = zip([128, 480, 850, 1210, 1560], ['[Step one]', '[Step two]', '[Step three]', '[Step four]', '[Step five]'])
deck.page(
    'tandem', 'white',
    title('[They steer, you pedal]'),
    draw(540, 340, 1000, 500, place(tandem(), 1046), alt='A bicycle for two', motion='ride'),
    block('[Them]', 986, 272, 184, 184, NAVY, round=18, size=44, motion='ride'),
    block('[You]', 752, 286, 170, 170, GREEN, round=85, size=44, motion='ride'),
    words('[What you do, and when they pay]', 128, 380, 440, 'serif', size=42),
    words('[What they keep, whatever happens]', 1500, 380, 330, 'serif', size=42),
    floor=[draw(0, 0, 1920, 70, path('M40 26H1900', stroke=WHITE, stroke_width=7, stroke_dasharray='54 42'))] +
          [words(name, x, 60, 340, 'caption', size=38) for x, name in stops],
    notes='''Two parties work together, and one of them leads. The navy square is whoever decides, here and in the rest of the deck. The road in the floor carries the steps.

Say what you do on one side and what they keep on the other. Then ride past the five steps in one sentence.''')

deck.page(
    'open-door', 'night',
    title('[Who opens the door,<br>and what you<br>bring]', 100),
    words('[The line that recalls the closed door]', 128, 520, 900, 'quote'),
    floor=[words('[What this is called, in plain words]', 128, 42, 960, 'caption')],
    front=[draw(1160, 850, 584, 94, place(doormat(), 1452)), welcome,
           draw(1180, 110, 640, 810, place(door(open=True), 1452), alt='The same door as before, now wide open'),
           block('[Who you<br>came for]', 1364, 526, 176, 218, NAVY, round=10, size=32),
           block('[Someone<br>they trust]', 1606, 620, 220, 220, TAN, NAVY, round=110, size=33),
           ball(1148, click=1, dx=204)],
    notes='''The answer to the closed door: same door, same place, but open. Someone they trust, the tan circle, is holding it.

Tell who that person is and why they opened. (Click: the ball goes in.) An image that comes back is what people remember, so use this page only if the closed door came before.''')

team = [(214, STEEL, TAN, NAVY), (326, PALE_TAN, DARK_TAN, NAVY), (214, NAVY, TAN, GREEN), (326, STEEL, TAN, WHITE), (214, PALE_TAN, TAN, DARK_TAN),
        (326, NAVY, DARK_TAN, PINK), (214, STEEL, DARK_TAN, GREEN)]
gap, x, faces, names = (1664 - sum(size for size, *_ in team)) / 6, 128, [], []
for size, *colors in team:
    faces.append(draw(x, 840 - size, size, size, place(portrait(size, *colors), x + size / 2), alt='[Name]'))
    names += [words('[Name]', x + size / 2 - 135, 24, 270, size=40, text_align='center', color=WHITE),
              words('[Role]', x + size / 2 - 135, 76, 270, 'small', size=25, text_align='center', color=STEEL)]
    x += size + gap
deck.page(
    'people', 'pink',
    title('[The people who build it]'),
    words('[How many you are, where, and what you have in common.]', 128, 222, 1600, 'serif'),
    *faces, floor=names,
    notes='''The team stands on the floor, big faces next to small ones, as in a real group photo. Replace each portrait() with a photo() in a circle of the same size, and ask people first.

You said "I" since the beginning. This is where you say who did the work.''')


# ================================================================ what they take home
deck.part('Say what it means and hand over to the room')

contacts, above = [300, 700, 1130, 1590], [(128, 424, 'left'), (350, 530, 'center'), (765, 460, 'center'), (1210, 384, 'center')]
way = 'M128 560Q232 600 300 792' + hops([(contact, 792) for contact in contacts], [150, 215, 290]) + 'M1590 792Q1650 430 1744 268'
deck.page(
    'bounces', 'lavender',
    title('[So, was it luck?]', 112),
    words('[Your answer, in five words]', 128, 232, 1100, 'quote', click=2),
    draw(100, 200, 1720, 640, trail(way, width=10, gap=28), alt='The path of the ball. It hits the floor four times and bounces higher each time.'),
    *(words('[What you had<br>done before]', x, y, 300, size=38, text_align=align, click=1) for x, y, align in above),
    ball(1744, 120, 288),
    floor=[words(f'[What happened,<br>number {i + 1}]', contact - 170, 26, 340, size=32, text_align='center') for i, contact in enumerate(contacts)],
    notes='''The whole talk on one page. In the floor, what happened to you. Above it, what you had done.

First go through the four events quickly, as if they were only luck. (Click: what you had done appears above each jump.) Go through them again. (Click: your answer.)''')

deck.page(
    'one-sentence', 'night',
    title('[The one sentence<br>they should repeat<br>tomorrow]', 128, w=1700),
    words('[Why you believe it, in one line.]', 128, 568, 1100, 'serif', size=54),
    floor=[words('[The last word, short]', 128, 34, 1664, 'caption', size=64)],
    front=[ball(1640, 160)],
    notes='''The sentence that people should repeat tomorrow. The ball rests on the floor, and nothing moves.

Say it slowly, once. Then explain it with the story you just told, not with a new idea.''')

turn = 112 + length('Your turn', 240)
deck.page(
    'your-turn', 'night',
    logo('horizontallogo', 128, 112, 99),
    words('[Ask me about one thing, a second one, or the one I skipped.]', 128, 296, 1000, 'serif'),
    giant('Your turn', 240, leading=1.2),
    draw(1360, 160, 460, 680, place(signpost(), 1588), alt='A board on a post'),
    qr('https://theaha.co', 1392, 192, 392),
    floor='[What they can do now, and where to write to you]',
    front=[ball(turn + 58, 80, motion='drop')],
    leave=None,
    notes='''The page that stays on screen during the questions, so it has to be useful: three subjects people can ask about, one way to reach you, and a QR code.

Suggest questions that you are happy to answer. Then stop talking.''')


if __name__ == '__main__':
    import guide  # The guide pages of the template. In your own deck, remove these two lines.
    guide.put_before(deck)
    deck.save(*sys.argv[1:])
