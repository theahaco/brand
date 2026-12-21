"""The guide pages of the template: how the style works, which page to take, what is in the prop room.

story.py puts them before its layouts. Your own deck doesn't need this file.
"""
from kit import *
from props import *

# What you need to say, the page that says it, and its picture.
INDEX = [
    ('Open the talk', 'open', 'Giant words'), ('Show a plan that broke', 'plan', 'A staircase'),
    ('Say what stopped you', 'closed-door', 'A closed door'), ('Set the scene', 'place', 'A place in the trees'),
    ('Make a choice', 'two-options', 'A video game'), ('Surprise with a number', 'one-number', 'A giant number'),
    ('Say who led to whom', 'doors-in-a-row', 'Doors in a row'), ('Show a result', 'number-and-wall', 'A wall of tiles'),
    ('Introduce two people', 'two-boxes', 'Two boxes'), ('Be two things at once', 'two-badges', 'Two badges'),
    ('Show a risk, then the fix', 'one-leg', 'A table on one leg'), ('Start a new chapter', 'now', 'One giant word'),
    ('Say what you do', 'three-objects', 'Three objects'), ('Show what you delivered', 'ship', 'A cargo ship'),
    ('Explain how it works', 'machine', 'A vending machine'), ('Make a count visible', 'town', 'A town'),
    ('Say who does what', 'tandem', 'A tandem'), ('Show how you get in', 'open-door', 'The same door, open'),
    ('Introduce the team', 'people', 'Portraits'), ('Look back at the story', 'bounces', 'The bounces'),
    ('Leave one sentence', 'one-sentence', 'The ball at rest'), ('Hand over to the room', 'your-turn', 'A board on a post'),
]


def paint_pot(color, width=284, height=330):
    """A pot of paint, with a drip."""
    half, lid = width / 2, width * .11
    drip = f'M{-half + 24:g} {-height}v84a17 17 0 0 0 34 0v-26a15 15 0 0 1 30 0v8a16 16 0 0 0 32 0V{-height}Z'
    return ''.join([rect(-half, -height, width, height, STEEL), ellipse(0, 0, half, lid * .5, STEEL), rect(-half, -height * .6, width, height * .42, WHITE),
                    ellipse(0, -height, half, lid, DARK_STEEL), ellipse(0, -height, half - 12, lid - 5, color), path(drip, color)])


def put_before(deck):
    """Add the guide pages in front of the pages of the deck."""
    guide = Deck(deck.title, 'The Aha Company story deck, version 1.0, December 2026')
    guide.part('How the story deck works')
    first = 8  # the page number of the first layout, after the seven guide pages
    page_of = {id: first + i for i, id in enumerate(deck.pages)}

    roofs = [(300, 556), (668, 501), (986, 646), (1352, 448), (1800, 840)]  # what the ball bounces on
    guide.page(
        'story-deck', 'pink',
        words('Story deck', 116, 84, 1300, 'title', size=200, name='h1'),
        logo('horizontallogo', 1502, 112, 99, NAVY),
        draw(0, 180, 1920, 660, trail('M128 420Q230 400 300 508' + hops([(x, y - 48) for x, y in roofs], [70, 60, 60, 40])),
             place(pine(250, MAUVE), 70), place(pine(330, MAUVE), 520), place(tall_tree(300, MAUVE, MAUVE), 1210), place(pine(270, MAUVE), 1885),
             place(building(), 300, scale=.7), place(tree(170, 60), 520), place(door(), 668, scale=.5), place(tandem(), 976, scale=.5),
             place(vending_machine(), 1352, scale=.55), place(plant(), 1580, 660, .62), place(lamp(), 1680, 655, .62), place(box(), 1625, scale=.6),
             alt='A building, a door, a tandem, a vending machine and a cardboard box in a row, and a ball that bounced over them'),
        floor='For talks, schools, meetups and hackathons. For a bank, take the master deck.',
        front=[ball(1800)],
        notes='''A template for talks. Every page has one floor, one ball and one drawing. Seven guide pages come first, then twenty-two layouts.

For a deck that is sent and read, or for a bank, a regulator or an advisory firm, use the Aha master deck in the same folder.''')

    lamp_x = 1500
    guide.page(
        'how-it-works', 'night',
        title('One floor, one ball,<br>one drawing per page'),
        words('The title says what happened, in two lines.<br>The rest is for your voice.', 128, 320, 900, 'serif', size=42),
        draw(900, 240, 900, 600, polygon([(lamp_x + 246, 594), (lamp_x - 128, 352), (lamp_x - 430, 840), (lamp_x + 130, 840)], SOFT_NAVY),
             place(lamp(TAN), lamp_x, scale=2.2), alt='A desk lamp that lights the ball'),
        words('An object that everybody<br>knows does the talking', 1240, 116, 552, 'serif', size=42, text_align='right'),
        words('The ball is the hero:<br>you, your team<br>or the audience', 500, 640, 520, 'serif', size=42, text_align='right'),
        floor='Everything stands on the floor, and the floor carries one caption',
        front=[ball(1240, 120, motion='drop')],
        notes='''The anatomy of a page. A big title says what happened. One drawing of an everyday object stands on the floor. The ball is the hero. The floor carries one caption and the footer line.

What is not there matters too: no small title above the title, no subtitle by default, no bullets, no icons, no rows of cards.''')

    guide.page(
        'the-cast', 'white',
        title('Three characters,<br>always the same'),
        block('You', 200, 580, 260, 260, GREEN, round=130, size=60, motion='drop'),
        block('A friend', 830, 580, 260, 260, TAN, NAVY, round=130, size=46),
        block('Them', 1370, 420, 420, 420, NAVY, round=34, size=76),
        floor=[words(text, x - 260, 26, 520, 'caption', size=40, text_align='center') for x, text in
               ((330, 'The ball'), (960, 'The tan circle'), (1580, 'The square'))] +
              [words(text, x - 260, 82, 520, 'small', text_align='center') for x, text in
               ((330, 'You, your team or the audience'), (960, 'Someone the square trusts'), (1580, 'Whoever says yes or no'))],
        notes='''A small cast that keeps its meaning from the first page to the last. The ball is the hero and green belongs to it. The navy square is whoever decides: a client, a jury, a boss. The tan circle is someone the square already trusts.

Introduce the ball out loud on the first page. The other two explain themselves. A talk without them is fine: one hero is enough.''')

    pictures = [(290, '“We depended<br>on one client”', 'A table on one leg', place(box(300, 142, 46), 0, -121, .33) + place(table() + torn_leg(), 0, 0, .33)),
                (625, '“They lead,<br>we do the work”', 'A tandem', place(tandem(), 0, 0, .33)),
                (960, '“You pay, you get<br>it right away”', 'A vending machine', place(vending_machine(), 0, 0, .43)),
                (1295, '“Nobody<br>let me in”', 'A closed door', place(door(), 0, 0, .45)),
                (1630, '“Twelve teams<br>rely on us”', 'Twelve houses', town(12, 280, 4, 100))]
    guide.page(
        'find-the-picture', 'lavender',
        title('First the sentence,<br>then the object'),
        *(words(sentence, x - 165, 360, 330, 'quote', size=38, text_align='center') for x, sentence, *_ in pictures),
        draw(120, 500, 1680, 340, *(place(drawing, x) for x, *_, drawing in pictures),
             alt='A table on one leg, a tandem, a vending machine, a closed door and twelve houses'),
        floor=[words(name, x - 165, 40, 330, 'caption', size=32, text_align='center') for x, _, name, _ in pictures],
        notes='''How to find a drawing. Say the sentence that people should remember, out loud. Then look for an everyday object that does the same thing: it holds, it falls, it opens, it carries.

If you need to explain the object, it is the wrong one. A light bulb, a rocket, a handshake and a puzzle say nothing.''')

    def half_index(rows, x):
        """One side of the board."""
        def row(kind, *cells):
            looks = 'width:49%;padding:4px 12px', f'width:41%;padding:4px 12px;color:{TAN}', 'width:10%;padding:4px 12px;text-align:right'
            return tag('tr', *(tag(kind, cell, style=look) for cell, look in zip(cells, looks)))

        return tag('table', row('th', 'To…', 'Take', 'Page'), *(row('td', say, picture, str(page_of[id])) for say, id, picture in rows),
                   style=css(position='absolute', left=x, top=234, width=780, font_size=26, color=WHITE))

    guide.page(
        'choose-a-page', 'white',
        title('What do you need to say?', y=88),
        draw(128, 212, 1664, 628, rect(300, 780, 28, 60, TAN), rect(1592, 780, 28, 60, TAN), rect(128, 212, 1664, 576, NAVY, 22)),
        half_index(INDEX[:11], 160), half_index(INDEX[11:], 980),
        floor='Take the page, not the picture: the best drawings come from your own story',
        notes='''The twenty-two layouts, sorted by what you need to say. Each one has its own notes: when to use it, how to change it, what happens on a click.

Use the frame of a page, meaning where the words, the floor and the ball are. Then draw the object that belongs to your story.''')

    def shelf(foot, left, right, *props):
        """Props side by side with even gaps: [(name, middle, drawing)]. Each comes as name, drawing, width, scale."""
        gap = (right - left - sum(width * scale for _, _, width, scale in props)) / (len(props) - 1)
        row = []
        for name, shape, width, scale in props:
            row.append((name, left + width * scale / 2, place(shape, left + width * scale / 2, foot, scale)))
            left += width * scale + gap
        return row

    three_houses = place(house(0, NAVY, DARK_TAN), -60, 0) + place(house(1, TAN, NAVY), 0, 0) + place(house(2, DARK_TAN, NAVY), 60, 0)
    top = shelf(330, 890, 1762, ('paper', paper(), 338, .5), ('coin', coin(120), 240, .75), ('laptop', laptop(), 528, .55),
                ('mug', mug(), 110, 1), ('lamp', lamp(), 180, .7))
    middle = shelf(585, 158, 1762, ('door', door(), 448, .28), ('building', building(), 548, .4), ('pine', pine(200), 112, 1),
                   ('tree', tree(180, 64), 128, 1), ('tall_tree', tall_tree(190), 104, 1), ('picture', picture(), 150, .85),
                   ('signpost', signpost(), 424, .28), ('toolbox', toolbox(), 480, .42), ('crane', crane(), 600, .28), ('container', container(), 516, .36))
    bottom = shelf(840, 158, 1762, ('box', box(), 500, .42), ('plant', plant(), 240, .75), ('tandem', tandem(), 960, .35),
                   ('vending_machine', vending_machine(), 492, .29), ('wheel', wheel(), 270, .64), ('portrait', portrait(160), 160, 1),
                   ('house', three_houses, 170, 1.25), ('ticket', ticket(), 74, 1.35))
    guide.page(
        'prop-room', 'pink',
        title('The prop room'),
        words('Everyday objects from props.py. Take one, or start from one to draw yours.', 128, 216, 660, 'serif', size=38),
        draw(128, 130, 1664, 710, rect(860, 330, 932, 44, DARK_TAN), rect(128, 585, 1664, 44, DARK_TAN),
             *(shape for *_, shape in top + middle + bottom), alt='Twenty-three drawings on shelves'),
        *(words(name, x - 130, y + 6, 260, size=24, color=WHITE, text_align='center') for y, row in ((330, top), (585, middle)) for name, x, _ in row),
        floor=[words(name, x - 130, 14, 260, size=24, text_align='center') for name, x, _ in bottom] +
              [words('and doors_in_a_row, ship, waves, town, wall, table, badge, cap, tie, sprite…', 128, 72, 1664, 'caption', size=34)],
        notes='''Everything in props.py stands at (0, 0) and can be placed, scaled and turned: place(lamp(), 1500, scale=2).

To draw a new object, look at a photo of it, keep the three shapes that make it recognizable, and use only the colors of the next page. If it takes more than twelve lines, it is too detailed.''')

    pots = [(NAVY, 'Navy'), (GREEN, 'Green'), (TAN, 'Tan'), (PINK, 'Pink'), (LAVENDER, 'Lavender')]
    tints = [DARK_TAN, MID_TAN, PALE_TAN, STEEL, DARK_STEEL, SOFT_NAVY, DARK_GREEN, MAUVE, SLATE]
    guide.page(
        'colors', 'lavender',
        title('Flat colors only'),
        words('No gradient, no shadow, no outline around the shapes. Green is for the ball, and for what it builds.', 128, 216, 1100, 'serif', size=42),
        draw(100, 440, 1720, 400, *(place(paint_pot(color), 270 + 345 * i) for i, (color, _) in enumerate(pots)), alt='Five pots of paint'),
        *(words(f'{name}<br>{color}', 270 + 345 * i - 130, 666, 260, size=36, text_align='center') for i, (color, name) in enumerate(pots)),
        draw(1322, 224, 470, 110, *(circle(1347 + 52 * i, 279, 25, tint) for i, tint in enumerate(tints)), alt='Nine tints for drawings'),
        words('Tints, for drawings', 1322, 160, 470, size=30, text_align='right'),
        floor='The sky changes often. The floor is navy, or pink at night.',
        notes='''The brand colors, flat. Skies: white, lavender, pink, green, and night, which is navy. Change the sky at almost every page: it gives the rhythm. Green skies are for a result, once per deck.

Type: Space Grotesk Bold from 88 px for titles, up to 720 px for a word that stands on the floor. Spectral for quotes and sentences, 42 px or more. Nothing under 24 px.''')

    deck.pages = guide.pages | deck.pages
    deck.parts = {'guide': guide.parts['s1']} | deck.parts
