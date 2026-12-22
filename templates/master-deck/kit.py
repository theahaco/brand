"""What a page is made of: words, painted boxes, statuses, arrows. Sizes are pixels on a page of 1920 x 1080."""
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
FOOT = 1004  # the band starts here: a field of color runs down to it


class Deck:
    def __init__(self, title, lang='en', confidential=True):
        self.title, self.lang, self.confidential = title, lang, confidential
        self.pages, self.parts = [], []

    def part(self, text):
        """The next page opens this part of the outline."""
        self.parts.append([text, None])

    def page(self, id, name, *body, notes='', night=False):
        """name is the short word shown in the band. night paints the whole page navy."""
        if self.parts and not self.parts[-1][1]:
            self.parts[-1][1] = id
        right = {'en': ' Confidential.', 'fr': ' Confidentiel.'}[self.lang] if self.confidential else ''
        band = ('<div class="band"><img class="band-mark" src="/_blob/logomark_blue" alt="The Aha Company">'
                f'<p class="band-text">© {datetime.now().year} The Aha Company.{right}</p><p class="band-name">{name}</p><div class="band-page"></div></div>')
        attributes = f'id="{id}"' + (' lang="fr"' if self.lang == 'fr' else '') + (' class="night"' if night else '')
        html = f'<section {attributes}>\n' + '\n'.join(gather(filter(None, body))) + f'\n{band}\n<aside>{notes}</aside>\n</section>\n'
        if self.lang == 'fr':
            html = re.sub(r'>([^<]+)<', lambda words: f'>{french(words[1])}<', html)
        self.pages.append((id, html))

    def save(self, folder='project'):
        """Write the files of a Claude Slides deck. Once the pictures are uploaded there, pictures.json gives their
        ids, {"logomark_blue": "its id", ...}, and this writes the ids in place of the names."""
        out, pictures = Path(folder), Path('pictures.json')
        pictures = json.loads(pictures.read_text(encoding='utf-8')) if pictures.exists() else {}
        (out / 'slides').mkdir(parents=True, exist_ok=True)
        for old in (out / 'slides').glob('*.html'):
            old.unlink()
        for id, html in self.pages:
            html = re.sub(r'/_blob/([\w-]+)', lambda found: '/_blob/' + pictures.get(found[1], found[1]), html)
            (out / 'slides' / f'{id}.html').write_text(html, encoding='utf-8')
        (out / 'deck.css').write_text((HERE / 'deck.css').read_text(encoding='utf-8'), encoding='utf-8')
        google = 'https://fonts.googleapis.com/css2?family='
        index = out / 'deck.json'
        born = json.loads(index.read_text(encoding='utf-8'))['createdOnFiles'] if index.exists() else {'v': 1, 'at': f'{datetime.now(timezone.utc):%Y-%m-%dT%H:%M:%SZ}'}
        index.write_text(json.dumps({
            'v': 5, 'createdOnFiles': born, 'lists': 'css', 'format': {'v': 1, 'shared': ['project/deck.css']},
            'title': self.title, 'cover': self.pages[0][0], 'order': [id for id, _ in self.pages],
            'sections': {f's{i}': {'description': text, 'start': start} for i, (text, start) in enumerate(self.parts, 1)},
            'faces': {'space-grotesk': {'family': 'Space Grotesk', 'href': google + 'Space+Grotesk:wght@300..700&display=swap'},
                      'spectral': {'family': 'Spectral', 'href': google + 'Spectral:ital,wght@0,400;0,500;0,600;1,400&display=swap'}},
            'designSystems': []}, indent=2, ensure_ascii=False), encoding='utf-8')
        return f'{len(self.pages)} pages in {out}/'


PLACED = re.compile(r'<(\w+) class="a ?([^"]*)" style="left:([-\d.]+)px;top:([-\d.]+)px;width:([\d.]+)px(?:;height:([\d.]+)px)?')


def gather(items):
    """Put words and logos inside the field of color they stand on, so that both move together in Claude Slides."""
    page, fields = [], []
    for item in items:
        found = PLACED.match(item)
        if found:
            kinds, (x, y, w, h) = set(found[2].split()), (float(n or 40) for n in found.groups()[2:])
            words = found[1] in ('p', 'h1', 'h2', 'img') or kinds & {'mid', 'st', 'logo', 'pic'}
            home = [f for f in fields if f[1] <= x and x + w <= f[1] + f[3] and f[2] <= y and y + h <= f[2] + f[4]] if words else []
            if home:
                i, left, top, *_ = home[-1]
                item = item.replace(f'left:{found[3]}px;top:{found[4]}px', f'left:{x - left:g}px;top:{y - top:g}px', 1)
                page[i] = page[i][:-len('</div>')] + item + '</div>'
                continue
            if found[1] == 'div' and kinds & {'navy', 'tint', 'white'} and min(w, h) > 60 and (w, h) != (1920, FOOT):
                fields.append((len(page), x, y, w, h))
        page.append(item)
    return page


def french(text):
    """The no-break spaces of French."""
    text = re.sub(r' ([:;?!»%€])', '\u202f\\1', text)
    return text.replace('« ', '«\u202f')


# ---- boxes --------------------------------------------------------------------------------------------------

def place(x, y, w, h=None):
    return f'left:{x:g}px;top:{y:g}px;width:{w:g}px' + (f';height:{h:g}px' if h else '')


def box(x, y, w, h, paint='', *inside):
    """A box, painted navy, tint, white, half or rule. What stands inside counts from its corner."""
    return f'<div class="a{" " + paint if paint else ""}" style="{place(x, y, w, h)}">{"".join(inside)}</div>'


def mid(x, y, w, h, *inside, paint=''):
    """Lines made with p() and h(), one under the other, in the middle of the height."""
    return f'<div class="a mid{" " + paint if paint else ""}" style="{place(x, y, w, h)}">{"".join(inside)}</div>'


# ---- words --------------------------------------------------------------------------------------------------

def p(kind, words, top=0, tag='p'):
    """A line for mid(). kind: a size (say, l, t, s, n, n2, n3) and w for white, v for navy, b for bold, r or c to align."""
    return f'<{tag} class="{kind}"' + (f' style="margin-top:{top}px"' if top else '') + f'>{words}</{tag}>'


def h(kind, words, top=0):
    """A heading for mid(). kind: xl, h or m, and w for white."""
    return p(kind, words, top, 'h2')


def text(x, y, w, kind, words, tag='p'):
    return f'<{tag} class="a {kind}" style="{place(x, y, w)}">{words}</{tag}>'


def head(x, y, w, kind, words):
    return text(x, y, w, kind, words, 'h2')


def title(words, w=1728, white=False):
    """Always at the same place, always at the same size."""
    return text(96, 64, w, 'title w' if white else 'title', words, 'h1')


def say(words, y=148, x=96, w=1728, white=False):
    """The one sentence under the title: y=148 under one line, y=230 under two."""
    return text(x, y, w, 'say w' if white else 'say', words)


# ---- marks --------------------------------------------------------------------------------------------------

def status(x, y, kind, words, white=False, w=780):
    """kind: live, progress, todo or decide. Only what is live is green."""
    mark = {'live': 'dot', 'progress': 'ring', 'todo': 'todo', 'decide': 'ask'}[kind]
    return f'<div class="a st{" on" if white else ""}" style="{place(x, y, w)}"><div class="{mark}"></div><p>{words}</p></div>'


def logo(name, alt, w, h):
    """A client logo: the official file, in its official colors."""
    return f'<img src="/_blob/{name}" alt="{alt}" style="width:{w}px;height:{h}px">'


def on_white(x, y, w, h, inside, pad=None):
    """The white field of a logo. inside: logo(...), or words in brackets that hold its place. pad: from the left, else centered."""
    inside = inside if inside.startswith('<') else f'<p>{inside}</p>'
    return f'<div class="a logo{"" if pad is None else " left"}" style="{place(x, y, w, h)}{f";padding-left:{pad}px" if pad else ""}">{inside}</div>'


def photo(x, y, w, h, name, alt):
    """A photo of assets/, in black and white. Words in brackets hold its place."""
    if name.startswith('['):
        return f'<div class="a pic" style="{place(x, y, w, h)}"><p>{name}</p></div>'
    return image(x, y, w, h, name, alt, 'cover')


def image(x, y, w, h, name, alt, fit='contain'):
    return f'<img class="a" src="/_blob/{name}" alt="{alt}" style="{place(x, y, w, h)};object-fit:{fit}">'


def icon(name, size=72):
    """A drawing of icons/, in Deep Blue and grey."""
    paths = re.findall(r'<path d="([^"]+)"([^>]*)/?>', (HERE / 'icons' / f'{name}.svg').read_text())
    return (f'<svg data-alt="decorative" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="{size}" height="{size}" style="width:{size}px;height:{size}px">'
            + ''.join(f'<path d="{d}" fill="{"#C9CED6" if "opacity" in rest else "#1A3B60"}"/>' for d, rest in paths) + '</svg>')


# ---- diagrams -----------------------------------------------------------------------------------------------

def who(x, y, w, h, kind, name, line=''):
    """A party. kind: you (the client), aha, chain (the network), third (somebody else), end (investors, users)."""
    small = f'<p class="s">{line}</p>' if line else ''
    return f'<div class="a {kind}" style="{place(x, y, w, h)}"><p>{name}</p>{small}</div>'


def arrow(x1, y1, x2, y2, color='#1A3B60', dashed=False, thick=4, both=False):
    """A straight arrow, across or down."""
    pad, across = 14, abs(x2 - x1) >= abs(y2 - y1)
    left, top, w, h = min(x1, x2) - pad, min(y1, y2) - pad, abs(x2 - x1) + 2 * pad, abs(y2 - y1) + 2 * pad
    ax, ay, bx, by = x1 - left, y1 - top, x2 - left, y2 - top

    def tip(tx, ty, sx, sy):
        if across:
            back = 20 if tx > sx else -20
            return f'M{tx:g} {ty:g}L{tx - back:g} {ty - 11:g}L{tx - back:g} {ty + 11:g}Z'
        back = 20 if ty > sy else -20
        return f'M{tx:g} {ty:g}L{tx - 11:g} {ty - back:g}L{tx + 11:g} {ty - back:g}Z'

    dx, dy = (16 if bx > ax else -16, 0) if across else (0, 16 if by > ay else -16)
    dash = ' stroke-dasharray="12 9"' if dashed else ''
    sx, sy = (ax + dx, ay + dy) if both else (ax, ay)
    shapes = (f'<path d="M{sx:g} {sy:g}L{bx - dx:g} {by - dy:g}" stroke="{color}" stroke-width="{thick}" fill="none"{dash}/>'
              f'<path d="{tip(bx, by, ax, ay)}" fill="{color}"/>' + (f'<path d="{tip(ax, ay, bx, by)}" fill="{color}"/>' if both else ''))
    return (f'<svg class="a" data-alt="decorative" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h:g}" width="{w:g}" height="{h:g}" '
            f'style="{place(left, top, w, h)}">{shapes}</svg>')


def table(x, y, w, widths, header, rows, ours=None):
    """widths in %. The first column is bold; ours paints a column (0 is the first)."""
    top = ''.join(f'<th style="width:{width}%">{cell}</th>' for width, cell in zip(widths, header))
    line = lambda row: ''.join(f'<td class="{"key" if i == 0 else "ours" if i == ours else ""}">{cell}</td>'.replace(' class=""', '') for i, cell in enumerate(row))
    return f'<table class="a" style="{place(x, y, w)}"><tr class="head">{top}</tr>' + ''.join(f'<tr>{line(row)}</tr>' for row in rows) + '</table>'
