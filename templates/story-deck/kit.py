"""The page kit of the Aha story deck: sky, floor, ball, words, shapes. Standard library only.

A slide is 1920 x 1080. The floor starts at y = 840 and everything stands on it.
Drawings use the coordinates of the slide, so a label placed at (x, y) lands on
the point (x, y) of the drawing under it.
"""
import datetime
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
LOGOS = HERE.parents[1] / 'logos'

WIDTH, HEIGHT, FLOOR, MARGIN = 1920, 1080, 840, 128

# The brand colors, their neutrals, then the few tints that drawings may use on top.
NAVY, GREEN, TAN, PINK = '#1A3B60', '#47A019', '#D6BDBE', '#F6E2FF'
LAVENDER, WHITE, DARK_TAN, SLATE, INK = '#FBF3FF', '#FFFFFF', '#A07577', '#3C4753', '#14181D'
STEEL, DARK_STEEL, SOFT_NAVY, HAZE = '#C5D3E3', '#AFC1D5', '#27496F', '#8FA3BA'
MID_TAN, PALE_TAN, DARK_GREEN, MAUVE = '#C4A7A9', '#E7D8D8', '#2F7A12', '#DDC8EC'

FONTS = {
    'space-grotesk': ('Space Grotesk', 'Space+Grotesk:wght@300..700'),
    'spectral': ('Spectral', 'Spectral:ital,wght@0,300;0,400;0,500;0,600;1,400;1,500'),
    'press-start-2p': ('Press Start 2P', 'Press+Start+2P'),
}


# ---------------------------------------------------------------- markup

def number(value):
    """12.0 -> '12', 12.345 -> '12.3'. Text stays as it is."""
    return value if isinstance(value, str) else f'{value:.1f}'.removesuffix('.0')


def tag(name, *inner, **attributes):
    """One element. class_ becomes class, stroke_width becomes stroke-width, None is left out."""
    opening = name + ''.join(f' {key.rstrip("_").replace("_", "-")}="{number(value)}"'
                             for key, value in attributes.items() if value is not None)
    return f'<{opening}>{"".join(inner)}</{name}>' if inner else f'<{opening}/>'


def css(**properties):
    """css(left=128, font_size=40, color=NAVY) -> 'left:128px;font-size:40px;color:#1A3B60'"""
    return ';'.join(f'{key.replace("_", "-")}:{value if isinstance(value, str) else number(value) + "px"}'
                    for key, value in properties.items() if value is not None)


def pinned(name, inner, kind, click=None, **style):
    """An element pinned to the slide. With click=2, it waits for the second click."""
    step = dict(class_=f'{kind} fragment', data_fragment_index=str(click)) if click else dict(class_=kind)
    return tag(name, inner, **step, style=css(**style))


# ---------------------------------------------------------------- shapes

def rect(x, y, w, h, fill, r=None, **more):
    return tag('rect', x=x, y=y, width=w, height=h, rx=r, fill=fill, **more)


def circle(x, y, r, fill, **more):
    return tag('circle', cx=x, cy=y, r=r, fill=fill, **more)


def ellipse(x, y, rx, ry, fill, **more):
    return tag('ellipse', cx=x, cy=y, rx=rx, ry=ry, fill=fill, **more)


def path(d, fill='none', **more):
    return tag('path', d=d, fill=fill, **more)


def polygon(points, fill, **more):
    return path('M' + 'L'.join(f'{number(x)} {number(y)}' for x, y in points) + 'Z', fill, **more)


def line(points, color, width, **more):
    return path('M' + 'L'.join(f'{number(x)} {number(y)}' for x, y in points), stroke=color, stroke_width=width,
                stroke_linecap='round', stroke_linejoin='round', **more)


def arrow(x1, x2, y, color=GREEN, width=8):
    """A straight horizontal arrow from x1 to x2."""
    back = -1 if x2 > x1 else 1
    return (line([(x1, y), (x2 + back * width * 2, y)], color, width) +
            polygon([(x2 + back * width * 3.6, y - width * 2), (x2, y), (x2 + back * width * 3.6, y + width * 2)], color))


def place(shape, x, y=FLOOR, scale=1, turn=0):
    """Put a prop on the slide. Props are drawn around (0, 0), the middle of their foot."""
    move = f'translate({number(x)} {number(y)})' + (f' rotate({turn})' if turn else '') + (f' scale({scale:g})' if scale != 1 else '')
    return tag('g', shape, transform=move)


def draw(x, y, w, h, *shapes, alt=None, motion=None):
    """A drawing that covers the box (x, y, w, h) of the slide. alt says what it shows; none for decoration."""
    about = dict(aria_label=alt) if alt else dict(data_alt='decorative')
    return tag('svg', *shapes, class_=motion, **about, style=css(position='absolute', left=x, top=y),
               width=w, height=h, viewBox=' '.join(map(number, (x, y, w, h))))


def logo(name, x, y, h, color=WHITE, alt='The Aha Company'):
    """'logomark' or 'horizontallogo' from the logos folder, in one flat color, cropped to what is visible."""
    source = (LOGOS / f'{name}_white.svg').read_text(encoding='utf-8')
    d = ''.join(re.findall(r'<path[^>]* d="([^"]+)"', source))
    d += ''.join(f'M{points}Z' for points in re.findall(r'<polygon[^>]* points="([^"]+)"', source))
    left, visible, scale = *{'logomark': (249.4, 663.6), 'horizontallogo': (250.7, 2353.2)}[name], h / 805
    shape = tag('g', path(d, color), transform=f'translate({x} {y}) scale({scale:.5f}) translate({-left} -250.7)')
    return draw(x, y, visible * scale, h, shape, alt=alt)


def photo(id, x, y, w, h, alt, fit='cover', **style):
    """A picture uploaded to the deck, by its id: photo('ID', 100, 514, 326, 326, 'Her name', border_radius=163).
    fit='contain' for a logo. The preview reads it from assets/ID."""
    return tag('img', src=f'/_blob/{id}', alt=alt, style=css(position='absolute', left=x, top=y, width=w, height=h, object_fit=fit, **style))


def qr(url, x, y, size, color=NAVY):
    """A QR code. The only thing here that needs a package: pip install qrcode"""
    import qrcode
    code = qrcode.QRCode(border=0)
    code.add_data(url)
    rows = code.get_matrix()
    d = ''.join(f'M{column} {row}h1v1h-1z' for row, cells in enumerate(rows) for column, dark in enumerate(cells) if dark)
    shape = tag('g', path(d, color, shape_rendering='crispEdges'), transform=f'translate({x} {y}) scale({size / len(rows):.4f})')
    return draw(x, y, size, size, shape, alt=f'QR code to {url}')


# ---------------------------------------------------------------- words

def words(text, x, y, w, kind='label', click=None, size=None, name='p', **style):
    """Text in a box w wide. kind is a class of deck.css: label, quote, serif, source, caption, small, pixel."""
    return pinned(name, text, kind, click, left=x, top=y, width=w, font_size=size, **style)


def title(text, size=88, y=104, w=1500, **more):
    return words(text, MARGIN, y, w, 'title', size=size, name='h2', **more)


def block(text, x, y, w, h, fill=NAVY, color=WHITE, round=None, size=40, click=None, motion=None, **more):
    """A painted box with its words in the middle. round=h/2 makes it a circle or a pill."""
    return pinned('p', text, f'block {motion or ""}'.strip(), click, left=x, top=y, width=w, height=h, background=fill,
                  color=color, border_radius=round, font_size=size, **more)


# Letter widths of Space Grotesk Bold, in thousandths of the font size.
LETTERS = {letter: width for width, letters in {
    254: ' ', 264: 'IÎÏ', 266: 'ilîï', 268: 'j', 294: ",'’", 298: '.:;!', 388: '/', 390: ')', 396: 'r', 398: '(',
    432: '-', 436: 'f', 452: '1', 456: 't', 514: '“”', 518: 'z', 524: 's', 534: 'F', 542: 'L', 548: 'v', 554: 'E7ÉÈÊ',
    564: 'k', 576: 'Z', 577: 'eéèêë', 578: 'a?àâ', 586: 'cç', 588: 'T', 591: '&', 592: 'x', 594: '2', 600: '58',
    604: 'P', 606: 'S$', 608: '3', 610: 'J', 612: 'oô', 616: 'hnuyùû', 618: 'V69', 620: '+×', 624: 'Y', 626: 'K',
    632: 'R', 634: 'AÀÂ', 636: '4', 638: 'bdgpq£', 644: 'CXÇ', 648: '0', 656: 'H', 662: 'G', 664: 'B', 666: 'D',
    670: 'N', 672: 'UÙÛ', 676: 'OQÔ', 678: '€', 758: '%', 784: 'w', 854: 'm', 882: 'M', 898: 'W'}.items() for letter in letters}


def length(text, size):
    """How wide a line of giant letters is. Counts the -2% letter spacing of .giant."""
    return sum(LETTERS.get(letter, 640) - 20 for letter in text) * size / 1000


def giant(text, size, x=112, leading=0.92, name='h2', color=None):
    """Words that stand on the floor. page() draws the floor over their feet, so round letters touch it."""
    if tails := set(text.split('<br>')[-1]) & set('gjpqyQ,;'):
        raise ValueError(f'the floor would hide the tail of {", ".join(sorted(tails))} in "{text}": use other words')
    lines, height = text.count('<br>') + 1, size * leading
    top = FLOOR - (lines - 1) * height - height / 2 - 0.346 * size
    return pinned(name, text, 'giant', left=x, top=top, font_size=size, line_height=height, color=color)


# ---------------------------------------------------------------- the ball

def ball(x, size=96, foot=FLOOR, motion=None, run=None, click=None, dx=0, dy=0, fill=GREEN):
    """The hero of the story. x is its middle, foot is what it stands on.
    motion, when the slide arrives: drop, hop (from the left), enter (from run pixels to the right) or bump.
    click with dx, dy: it moves on that click."""
    where = dict(left=x - size / 2, top=foot - size, width=size, height=size)
    look = dict(width=size, height=size, border_radius=size / 2, background=fill)
    if motion in ('enter', 'hop'):  # one box moves across while the ball inside it falls
        return pinned('div', tag('div', '', class_=f'{motion}-fall', style=css(**look)), motion, **where, **{'--run': run})
    if click:
        return pinned('div', '', 'ball move', click, **where | look | {'--dx': dx, '--dy': dy})
    return pinned('div', '', f'ball {motion or ""}'.strip(), **where | look)


def hops(points, heights):
    """The path of a ball that jumps from point to point. Each jump rises by its height above the higher end."""
    d = f'M{number(points[0][0])} {number(points[0][1])}'
    for (x1, y1), (x2, y2), height in zip(points, points[1:], heights):
        middle = 2 * (min(y1, y2) - height) - (y1 + y2) / 2
        d += f'Q{number((x1 + x2) / 2)} {number(middle)} {number(x2)} {number(y2)}'
    return d


def arrival(x, motion, run=-450, size=96):
    """The path of ball(x, motion='enter', run=run) or ball(x, motion='hop'), for its dotted trail."""
    y = FLOOR - size / 2
    fall, heights, left = {'enter': (860, [380, 130], [.713, .331, .107]), 'hop': (392, [230], [.605, 0])}[motion]
    contacts = [(x + run * part, y) for part in left]  # what is left of the run each time the ball touches the floor
    start = f'M{number(x + run)} {number(y - fall)}Q{number((x + run + contacts[0][0]) / 2)} {number(y - fall)} '
    return start + f'{number(contacts[0][0])} {number(y)}' + hops(contacts, heights)


def trail(d, color=GREEN, width=8, gap=26):
    """A dotted line along a path: where the ball has been."""
    return path(d, stroke=color, stroke_width=width, stroke_linecap='round', stroke_dasharray=f'1 {gap}')


# ---------------------------------------------------------------- the deck

class Deck:
    """deck = Deck('Title', 'Event, date'); deck.part('…'); deck.page('id', sky, …); deck.save()"""

    def __init__(self, title, footer, lang=None):
        """footer: the event and its date. lang: 'fr' for a deck in French."""
        self.title, self.footer, self.lang, self.pages, self.parts = title, footer, lang, {}, {}

    def part(self, description):
        """Start a part of the outline, in one sentence. The next page is its first."""
        self.parts[f's{len(self.parts) + 1}'] = {'description': description, 'start': None}

    def page(self, id, sky, *scene, floor=(), front=(), notes='', leave='push', ground=None):
        """One slide. sky: white, lavender, pink, green, or night, which turns the floor pink.
        scene: title first, then the drawing and its words, from back to front.
        floor: a caption, or a list of words with y counted from the floor. front: what stands before the floor.
        leave: push, fade, zoom or None, how the slide goes away. ground='grass' makes the floor green."""
        for part in self.parts.values():
            part['start'] = part['start'] or id
        if isinstance(floor, str):
            floor = [words(floor, MARGIN, 42, 1664, 'caption')]
        mark = logo('logomark', MARGIN, 142, 29, NAVY if sky == 'night' else WHITE, alt=None)
        base = pinned('div', ''.join([*floor, mark, words(self.footer, 166, 143, 1400, 'event'),
                                      tag('div', '', class_='number')]), f'floor {ground or ""}'.strip())
        going = {'zoom': dict(data_transition='fade', data_transition_style='zoom 700ms')}.get(leave, dict(data_transition=leave))
        self.pages[id] = tag('section', '\n', '\n'.join([*scene, base, *front, tag('aside', notes.strip())]), '\n',
                             id=id, class_=sky, lang=self.lang, **going) + '\n'

    def save(self, folder='project'):
        """Write the files of a Claude Slides deck. An index that is already there keeps its other keys."""
        folder = Path(folder)
        slides, index = folder / 'slides', folder / 'deck.json'
        slides.mkdir(parents=True, exist_ok=True)
        for old in slides.glob('*.html'):
            old.unlink()
        for id, html in self.pages.items():
            (slides / f'{id}.html').write_text(html, encoding='utf-8')
        (folder / 'deck.css').write_text((HERE / 'deck.css').read_text(encoding='utf-8'), encoding='utf-8')

        everything = ''.join(self.pages.values())
        fonts = {key: {'family': family, 'href': f'https://fonts.googleapis.com/css2?family={query}&display=swap'}
                 for key, (family, query) in FONTS.items() if key != 'press-start-2p' or 'class="pixel' in everything}
        now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
        deck = json.loads(index.read_text(encoding='utf-8')) if index.exists() else {'designSystems': []}
        deck = {'createdOnFiles': {'v': 1, 'at': now}} | deck | {
            'v': 5, 'lists': 'css', 'format': {'v': 1, 'shared': ['project/deck.css']}, 'title': self.title,
            'cover': next(iter(self.pages)), 'order': list(self.pages), 'sections': self.parts, 'faces': fonts}
        index.write_text(json.dumps(deck, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print(f'{len(self.pages)} slides in {folder}')
