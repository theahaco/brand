"""The layouts: one function per page, in the order of the deck. Each takes the words and gives back what to draw.

Use them in a deck like this (master.py has an example of every page):

    deck.page('figure', 'Track record', *figure('€40M', 'subscribed in the first month', 'Source: the fund, May 2027'))

Words in a line break where you write <br>. A logo is logo('its-file', 'Its name', width, height), and a photo is the
name of a file of assets/: for both, words in brackets hold the place until you have the file. A status is
('live', 'Live since Q1 2026'); the others are progress, todo and decide.
"""
from kit import *


def _rows(top, bottom, n, joint=8):
    """n equal rows between two heights, with a joint between them: (y, height) for each."""
    height = (bottom - top - joint * (n - 1)) / n
    return [(top + i * (height + joint), height) for i in range(n)]


def _joints(x, w, rows):
    return [box(x, y - 8, w, 8, 'tint') for y, _ in rows[1:]]


# ---- To introduce ourselves ---------------------------------------------------------------------------------

def cover(name, sentence, date):
    """No picture. The name in two lines, the sentence in one or two. On a navy page (night=True)."""
    return (image(96, 80, 420, 144, 'horizontallogo_white', 'The Aha Company'), text(1124, 132, 700, 'l w r', date),
            text(90, 466, 1800, 'giant w', name, 'h1'), text(96, 828, 1600, 'say w', sentence))


def who_we_are(name, sentence, clients, label, others):
    """Title in two lines on navy, then a wall of logos on white: three clients, and three or four others."""
    body = [box(0, 0, 1920, 344, 'navy'), title(name, white=True), say(sentence, 230, white=True)]
    wide = (1920 - 8 * (len(clients) - 1)) / len(clients)
    body += [on_white(i * (wide + 8), 344, wide, 350, one) for i, one in enumerate(clients)]
    body += [box((i + 1) * (wide + 8) - 8, 344, 8, 350, 'tint') for i in range(len(clients) - 1)]
    body.append(box(0, 694, 1920, 8, 'tint'))
    small = (1920 - 376 - 8 * len(others)) / len(others)
    body.append(mid(96, 702, 272, 302, p('say', label)))
    for i, one in enumerate(others):
        x = 376 + i * (small + 8)
        body += [box(x, 702, 8, 302, 'tint'), on_white(x + 8, 702, small, 302, one)]
    return body


def what_we_build(name, label, offers):
    """Three offers on white, who each one is for on navy. offers: (heading, text, for whom)."""
    rows = _rows(196, FOOT, len(offers))
    body = [box(1244, 196, 676, 808, 'navy'), title(name, 1100), text(1320, 88, 504, 'say', label), *_joints(0, 1920, rows)]
    for (y, height), (heading, words, whom) in zip(rows, offers):
        body += [mid(96, y, 1120, height, h('xl', heading), p('l', words, 10)), mid(1320, y, 560, height, h('xl w', whom))]
    return body


def four_cases(name, sentence, cases):
    """Four equal tiles, each with its logo in a white window. cases: (logo, heading, text, status)."""
    body = [title(name, 900), text(1010, 88, 850, 'say', sentence)]
    for i, (one, heading, words, state) in enumerate(cases):
        x, y = 96 + 870 * (i % 2), 176 + 406 * (i // 2)
        body.append(box(x, y, 858, 394, 'tint', on_white(16, 16, 826, 122, one, 28), head(44, 162, 790, 'h', heading),
                        text(44, 213, 800, 't', words), status(44, 326, *state)))
    return body


def one_case(name, one, words, dates, heading, lines):
    """One project in depth. dates: (when, what). lines: what it changed, one sentence each."""
    body = [box(0, 0, 880, FOOT, 'navy'), title(name, 760, white=True), on_white(96, 300, 688, 190, one), text(96, 556, 740, 'say w', words)]
    for i, (when, what) in enumerate(dates):
        body.append(box(880, 184 * i, 1040, 184, '' if i % 2 else 'tint', mid(64, 0, 260, 184, p('l b v', when)), mid(330, 0, 680, 184, p('l', what))))
    y = 184 * len(dates) + 64
    return body + [box(944, y, 900, 320, '', h('h', heading), *(p('t', line, 20) for line in lines))]


def three_points(name, sentence, points, figures):
    """Three points of the same weight, and three figures on navy. figures can be left out: [] ."""
    body = [title(name), say(sentence)]
    for i, (heading, words) in enumerate(points):
        body += [head(96 + 587 * i, 290, 545, 'h', heading), text(96 + 587 * i, 349, 545, 'l', words)]
    if figures:
        body.append(box(0, 644, 1920, 360, 'navy'))
        for i, (number, words) in enumerate(figures):
            body += [text(92 + 587 * i, 708, 560, 'n w', number), text(96 + 587 * i, 842, 545, 'l w', words)]
    return body


def how_we_work(name, picture, alt, promises, label, steps):
    """Four promises beside the photo of the team, and the steps of a project on navy. promises: (icon, heading, text)."""
    body = [photo(1000, 0, 920, 874, picture, alt), title(name, 880)]
    for i, (drawing, heading, words) in enumerate(promises):
        y = 250 + i * 154
        body += [box(92, y + 4, 72, 72, '', icon(drawing)), head(188, y, 790, 'h', heading), text(188, y + 49, 790, 't', words)]
    body += [box(0, 874, 1920, 130, 'navy'), mid(96, 874, 330, 130, p('say w', label))]
    width = 1400 / len(steps)
    for i, step in enumerate(steps):
        x = 440 + i * width
        body += [text(x, 910, 40, 'n3 w', i + 1), mid(x + 46, 874, width - 50, 130, p('t b w', step))]
    return body


SILHOUETTE = ('<svg data-alt="decorative" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 245 245" width="245" height="245" style="width:245px;height:245px">'
              '<rect width="245" height="245" fill="#C9CED6"/><circle cx="122" cy="98" r="43" fill="#8D9DB0"/><path d="M36 245C36 184 74 158 122 158S208 184 208 245Z" fill="#8D9DB0"/></svg>')


def people(name, sentence, team):
    """Up to ten people around the title, all the same size. team: (portrait or '', name, role, projects)."""
    cells = [(x, y) for y in (0, 253, 506, 759) for x in (0, 635, 1270)]
    cells = [cell for cell in cells if cell not in ((0, 0), (0, 253))]
    body = [box(0, 0, 1920, FOOT, 'tint'), box(0, 0, 627, 498, 'navy'), title(name, 520, white=True), text(96, 306, 520, 'say w', sentence)]
    for (x, y), (face, who_, role, projects) in zip(cells, team):
        width = 650 if x == 1270 else 627
        face = f'<img src="/_blob/{face}" alt="{who_}" style="width:245px;height:245px;object-fit:cover">' if face else SILHOUETTE
        body.append(box(x, y, width, 245, 'white', face, mid(269, 0, width - 271, 245, h('name', who_), p('f', role), p('f', projects))))
    return body


def networks(name, sentence, rows):
    """Networks or partners: the logo on white, why it matters on the tint. rows: (logo, heading, text)."""
    body = [title(name), say(sentence)]
    for (y, height), (one, heading, words) in zip(_rows(256, FOOT, len(rows)), rows):
        body += [on_white(0, y, 600, height, one, 96), mid(600, y, 1320, height, h('h', heading), p('l', words, 4), paint='tint pad')]
    return body


def quote(words, one, name, role):
    """What a client says, word for word, with a written agreement."""
    return (box(0, 0, 620, FOOT, 'navy'), on_white(96, 96, 428, 190, one), text(96, 800, 500, 'l b w', name), text(96, 850, 500, 't w', role),
            f'<div class="a mid" style="{place(716, 60, 1108, 880)}"><h1 class="lead">{words}</h1></div>')


# ---- To make the case ---------------------------------------------------------------------------------------

def problem(statement, sentence, points):
    """The problem in one sentence, as the client would say it, and three proofs. points: (heading, text)."""
    body = [box(0, 0, 1060, FOOT, 'navy'), text(96, 64, 900, 'state w', statement, 'h1'), text(96, 850, 900, 'say w', sentence)]
    rows = _rows(0, FOOT, len(points))
    for (y, height), (heading, words) in zip(rows, points):
        body.append(mid(1136, y, 720, height, h('xl', heading), p('l', words, 10)))
    return body + _joints(1060, 860, rows)


def figure(number, sentence, source):
    """One figure, one sentence: a pause between two full pages."""
    return (box(0, 0, 1920, 640, 'navy'), text(78, 112, 1800, 'big', number), text(96, 710, 1728, 'lead', sentence, 'h1'), text(96, 924, 1728, 's', source))


def four_reasons(name, sentence, reasons):
    """Four arguments of the same weight. reasons: (heading, text)."""
    body = [title(name), say(sentence), box(0, 300, 1920, 704, 'navy')]
    for i, (heading, words) in enumerate(reasons):
        x = 96 + 444 * i
        body += [box(x - 30, 372, 2, 560, 'half') if i else '', head(x, 484, 396, 'xl w', heading), text(x, 624, 396, 'l w', words)]
    return body


def two_audiences(name, sentence, sides, figures):
    """What it changes for one side and for the other. sides: two (heading, [(short, sentence), ...]). figures: (number, text)."""
    body = [title(name), say(sentence), box(960, 236, 960, 500, 'tint'), box(0, 736, 1920, 268, 'navy')]
    for x, (heading, gains) in zip((96, 1040), sides):
        body.append(head(x, 266, 800, 'xl', heading))
        for i, (short, words) in enumerate(gains):
            body += [head(x, 350 + i * 118, 800, 'm', short), text(x, 391 + i * 118, 820, 't', words)]
    for i, (number, words) in enumerate(figures):
        body += [text(94 + 444 * i, 800, 420, 'n2 w', number), text(96 + 444 * i, 890, 400, 't w', words)]
    return body


def before_after(name, sentence, heads, rows):
    """Four measures, before and after. rows: (what, before, after, change)."""
    spots = _rows(300, FOOT, len(rows))
    body = [box(1080, 220, 440, 784, 'navy'), title(name), say(sentence), text(700, 236, 340, 'say', heads[0]), text(1140, 236, 340, 'say w', heads[1]),
            box(0, 292, 1920, 8, 'tint'), *_joints(0, 1920, spots)]
    for (y, height), (what, before, after, change) in zip(spots, rows):
        body += [mid(96, y, 570, height, h('h', what)), mid(700, y, 360, height, p('n2 g', before)), mid(1140, y, 370, height, p('n2 w', after)),
                 mid(1580, y, 290, height, p('l b v', change))]
    return body


def chart(name, bars, takeaway, context, source):
    """One bar chart, its last bar in navy, and the sentence it proves. bars: (label, value, value as written)."""
    body = [box(1300, 0, 620, FOOT, 'navy'), title(name, 1120), mid(1364, 0, 480, FOOT, h('xl w', takeaway), p('l w', context, 28)), text(96, 936, 1150, 's', source)]
    top, pitch = max(value for _, value, _ in bars), 1110 / len(bars)
    for i, (label, value, written) in enumerate(bars):
        height, x = 540 * value / top, 96 + i * pitch
        body += [box(x, 850 - height, pitch - 20, height, 'navy' if i == len(bars) - 1 else 'half'), text(x - 10, 850 - height - 46, pitch, 't b v c', written), text(x - 10, 862, pitch, 't c', label)]
    return body


def comparison(name, sentence, header, rows, note):
    """Our way against the others, criterion by criterion. Our column is tinted."""
    return title(name), say(sentence), table(96, 248, 1728, [37, 21, 21, 21], header, rows, ours=1), text(96, 936, 1728, 's', note)


def three_offers(name, sentence, offers, best=1, recommended='What we recommend'):
    """Three ways to work together, on one pattern. offers: (heading, for whom, [(label, text), ...]). best is painted navy."""
    body = [title(name), say(sentence)]
    for i, (heading, whom, facts) in enumerate(offers):
        w = ' w' if i == best else ''
        lines = [text(36, 28, 500, 't w', recommended)] if w else []
        lines += [head(36, 82, 500, 'xl' + w, heading), text(36, 148, 500, 't' + w, whom)]
        for k, (label, words) in enumerate(facts):
            y = 262 + sum(98 + 38 * facts[j][1].count('<br>') for j in range(k))
            lines += [box(36, y, 496, 2, 'half'), text(36, y + 14, 500, 's' + w, label), text(36, y + 46, 500, 't b v' if not w else 't b w', words)]
        body.append(box(96 + 580 * i, 248, 568, 728, 'navy' if w else 'tint', *lines))
    return body


# ---- To explain ---------------------------------------------------------------------------------------------

def flow(name, sentence, steps, who_label, parties, why_label, changes):
    """Four steps on navy, who is involved, what it changes. steps and parties: (heading, text)."""
    body = [title(name), say(sentence), box(0, 248, 1920, 324, 'navy'), box(0, 572, 1920, 172, 'tint')]
    for i, (heading, words) in enumerate(steps):
        x = 96 + 444 * i
        body += [text(x - 4, 298, 100, 'n w', i + 1), head(x, 430, 420, 'h w', heading), text(x, 479, 420, 't w', words)]
        if i < len(steps) - 1:
            body.append(arrow(x + 112, 352, x + 372, 352, '#FFFFFF', thick=5))
    body += [mid(96, 572, 290, 172, p('say v', who_label)), mid(96, 744, 290, 260, p('say v', why_label))]
    for i, (heading, words) in enumerate(parties):
        body.append(mid(400 + 360 * i, 572, 390 if i == len(parties) - 1 else 350, 172, h('m', heading), p('t', words, 2)))
    for i, words in enumerate(changes):
        body.append(mid(540 + 444 * i, 744, 420, 260, h('m', words)))
    return body


def six_steps(name, sentence, steps, stays, goes):
    """A longer process, and what moves on chain. steps: (heading, text). stays and goes: (heading, [lines])."""
    body = [title(name), say(sentence), box(1180, 236, 740, 380, 'tint'), box(1180, 616, 740, 388, 'navy')]
    for i, (heading, words) in enumerate(steps):
        y = 246 + i * 124
        body += [text(94, y + 6, 60, 'n3', i + 1), head(180, y, 960, 'm', heading), text(180, y + 41, 980, 't', words)]
    for y, white, (heading, lines) in ((270, '', stays), (650, ' w', goes)):
        body.append(head(1250, y, 620, 'xl' + white, heading))
        body += [text(1250, y + 84 + i * 60, 620, 'l' + white, line) for i, line in enumerate(lines)]
    return body


def today_target(name, sentence, today, target, parties, link, copy, register, changes):
    """How it runs today and how it would run. today, target: (heading, text). parties: (kind, name). changes: (heading, text)."""
    body = [title(name), say(sentence), box(0, 236, 1920, 236, 'tint')]
    body += [mid(96, 236, 300, 236, h('xl', today[0]), p('t', today[1])), mid(96, 500, 300, 270, h('xl', target[0]), p('t', target[1]))]
    for i, (kind, party) in enumerate(parties):
        x = 420 + 376 * i
        body += [who(x, 290, 276, 128, kind, party, copy if i else ''), who(x, 508, 276, 104, kind, party), arrow(x + 138, 620, x + 138, 676, both=True)]
        if i:
            body += [arrow(x - 90, 354, x - 10, 354), text(x - 100, 306, 100, 's c', link)]
    body.append(box(420, 684, 1404, 92, 'navy mid', p('m b w c', register)))
    for i, (heading, words) in enumerate(changes):
        body += [head(96 + 587 * i, 826, 550, 'm', heading), text(96 + 587 * i, 868, 550, 't', words)]
    return body


def scope(name, sentence, inside, outside, label, questions):
    """What is in, what stays out, and what is still to decide. inside, outside: (heading, [lines]). questions: (question, owner)."""
    body = [title(name), say(sentence), box(0, 236, 960, 460, 'navy'), box(960, 236, 960, 460, 'tint')]
    for x, white, (heading, lines) in ((96, ' w', inside), (1040, '', outside)):
        body.append(head(x, 272, 800, 'xl' + white, heading))
        body += [text(x, 356 + i * 74, 820, 'l' + white, line) for i, line in enumerate(lines)]
    body.append(mid(96, 696, 290, 308, p('say v', label)))
    for i, (question, owner) in enumerate(questions):
        body.append(mid(420 + 478 * i, 696, 450, 308, h('m', question), p('t', owner, 8)))
    return body


def architecture(name, sentence, layers):
    """The layers of a system, one row each. layers: (name, [(kind, box, small text), ...]). Kinds are in kit.who."""
    rows = _rows(236, FOOT, len(layers))
    body = [title(name), say(sentence), box(0, 236, 420, 768, 'navy')]
    for (y, height), (layer, boxes) in zip(rows, layers):
        width = (1344 - 40 * (len(boxes) - 1)) / len(boxes)
        body += [box(420, y, 1500, height, 'tint'), mid(96, y, 310, height, h('h w', layer))]
        body += [who(480 + i * (width + 40), y + 28, width, height - 56, *one) for i, one in enumerate(boxes)]
    body += [box(0, y - 8, 1920, 8, 'white') for y, _ in rows[1:]]
    return body + [arrow(694, y - 34, 694, y + 26, both=True) for y, _ in rows[1:]]


def sequence(name, parties, messages):
    """Who sends what to whom, in order. parties: (kind, name). messages: (from, to, words), counted from 0; add 'dashed' for an answer."""
    pitch = 1728 / len(parties)
    middle = [96 + pitch * (i + .5) for i in range(len(parties))]
    body = [title(name)] + [box(x - 1, 270, 2, 714, 'half') for x in middle]
    body += [who(x - pitch / 2 + 14, 178, pitch - 28, 92, *party) for x, party in zip(middle, parties)]
    step = 700 / len(messages)
    for i, (start, end, words, *dashed) in enumerate(messages):
        y, a, b = 336 + i * step, middle[start], middle[end]
        away = 6 if b > a else -6
        body += [text(min(a, b) + 16, y - 42, abs(a - b) - 32, 't c white', words), arrow(a + away, y + 6, b - away, y + 6, dashed=bool(dashed))]
    return body


def day(name, sentence, hours, key):
    """One business day, hour by hour. hours: (time, what happens, detail, who). key is the row painted navy, from 0."""
    body = [title(name), say(sentence)]
    for i, ((y, height), (time, what, detail, party)) in enumerate(zip(_rows(236, FOOT, len(hours)), hours)):
        w = ' w' if i == key else ''
        body += [box(0, y, 1920, height, 'navy' if w else 'tint'), mid(96, y, 260, height, p('n3' + w, time)),
                 mid(380, y, 1060, height, h('m' + w, what), p('t' + w, detail)), mid(1480, y, 400, height, p('t b' + (w or ' v'), party))]
    return body


def fact_sheet(name, words, facts, rows):
    """One product on one page, often in the appendix. facts: (label, value). rows: (heading, text)."""
    body = [box(0, 0, 800, FOOT, 'navy'), title(name, 700, white=True), text(96, 236, 640, 'say w', words)]
    start = 944 - 72 * len(facts)
    for i, (label, value) in enumerate(facts):
        body += [box(96, start + i * 72, 624, 2, 'half'), text(96, start + 18 + i * 72, 280, 't w', label), text(380, start + 18 + i * 72, 360, 't b w', value)]
    spots = _rows(0, FOOT, len(rows))
    for (y, height), (heading, line) in zip(spots, rows):
        body += [mid(872, y, 960, height, h('h', heading), p('l', line, 6))]
    return body + _joints(800, 1120, spots)


def glossary(name, terms):
    """Twelve words, one sentence each. terms: (word, sentence)."""
    lines = _rows(176, FOOT, 4)
    body = [title(name), box(0, 168, 1920, 836, 'tint')]
    for i, (word, sentence) in enumerate(terms):
        (x, w, pad), (y, height) = ((0, 660, 96), (668, 596, 42), (1272, 648, 42))[i % 3], lines[i // 3]
        body.append(box(x, y, w, height, 'white', mid(pad, 0, 510, height, h('m', word), p('t', sentence, 4))))
    return body


# ---- To run a project ---------------------------------------------------------------------------------------

def agenda(name, place_, total, parts):
    """The parts of a meeting. parts: (heading, text, minutes)."""
    rows = _rows(0, FOOT, len(parts))
    body = [box(0, 0, 700, FOOT, 'navy'), title(name, 560, white=True), text(96, 236, 560, 'say w', place_), text(96, 890, 560, 'xl b w', total), *_joints(700, 1220, rows)]
    for i, ((y, height), (heading, words, minutes)) in enumerate(zip(rows, parts)):
        body += [mid(776, y, 80, height, p('n2', i + 1)), mid(880, y, 740, height, h('h', heading), p('t', words)), mid(1640, y, 184, height, p('l v r', minutes))]
    return body


def objectives(name, goals):
    """What we want from the meeting: three verbs. goals: (verb, sentence). On a navy page (night=True)."""
    body = [title(name, white=True)]
    for (y, height), (verb, words) in zip(_rows(196, FOOT, len(goals), 0), goals):
        body += [box(96, y, 1728, 2, 'half'), mid(96, y, 620, height, h('state w', verb)), mid(760, y, 1064, height, p('say w', words))]
    return body


def roadmap(name, sentence, steps, get, need):
    """Three dated steps, the last one on navy, then what the client gets and what we need. steps: (when, heading, text). get, need: (label, [lines])."""
    body = [title(name), say(sentence)]
    for i, (when, heading, words) in enumerate(steps):
        w = ' w' if i == len(steps) - 1 else ''
        body.append(box(643 * i, 248, 635 if not w else 634, 372, 'navy' if w else 'tint',
                        text(96 if not i else 44, 36, 520, 'say' + w, when), head(96 if not i else 44, 98, 520, 'xl' + w, heading), text(96 if not i else 44, 174, 500, 't' + w, words)))
    for x, (label, lines) in ((96, get), (984, need)):
        body.append(text(x, 672, 820, 'say v', label))
        body += [box(x, 762 + i * 62, 14, 14, 'navy') + text(x + 36, 747 + i * 62, 800, 'l', line) for i, line in enumerate(lines)]
    return body


def gantt(name, sentence, periods, rows, today, marker, owners):
    """The plan, one bar per task. rows: (task, kind, start, end) in periods; kind: ours, client, third, or date (start only) for the last row.
    today is a place among the periods, marker its name; owners names the four kinds."""
    left, pitch = 620, 1204 / len(periods)
    body = [title(name), say(sentence)] + [text(left + i * pitch, 246, pitch, 't b v', period) for i, period in enumerate(periods)]
    step = 612 / len(rows)
    for i, (task, kind, start, *end) in enumerate(rows):
        y = 300 + i * step
        body += [box(0, y, 1920, step, 'tint' if i % 2 == 0 else 'white'), mid(96, y, 510, step, p('t b v', task))]
        body.append(_bar(left + start * pitch, y + step / 2, (end[0] - start) * pitch - 10 if end else 0, kind))
    x = left + today * pitch
    body += [box(x - 2, 292, 4, 620, 'navy'), text(x + 16, 912 - step / 2 - 19, 240, 't b v', marker)]
    for i, (kind, words) in enumerate(zip(('ours', 'client', 'third', 'date'), owners)):
        body += [_bar(96 + i * 400, 958, 56 if kind != 'date' else 0, kind, 28), text(170 + i * 400, 939, 310, 't', words)]
    return body


def _bar(x, y, width, kind, height=44):
    if kind == 'date':
        return (f'<svg class="a" data-alt="decorative" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" width="40" height="40" style="{place(x, y - 20, 40, 40)}">'
                '<path d="M20 2L38 20L20 38L2 20Z" fill="#1A3B60"/></svg>')
    paint = {'ours': 'navy', 'client': 'half', 'third': 'third'}[kind]
    return box(x, y - height / 2, width, height, paint)


def status_table(name, sentence, header, rows):
    """Who does what, and where it stands. rows: (what, what it does, owner, status)."""
    columns = ((96, 440), (560, 700), (1290, 290), (1600, 260))
    body = [title(name), say(sentence), box(0, 236, 1920, 64, 'navy')]
    body += [mid(x, 236, w, 64, p('t b w', words)) for (x, w), words in zip(columns, header)]
    step = 704 / len(rows)
    for i, (what, does, owner, (kind, words)) in enumerate(rows):
        y = 300 + i * step
        body += [box(0, y, 1920, step, 'tint' if i % 2 else 'white'), mid(96, y, 450, step, p('t b v', what)), mid(560, y, 720, step, p('t', does)),
                 mid(1290, y, 300, step, p('t', owner)), status(1600, y + step / 2 - 18, kind, words, w=300)]
    return body


def decisions(name, sentence, header, rows):
    """What has to be decided, by whom, and what we propose (on navy). rows: (decision, options, who decides, what we propose)."""
    spots = _rows(312, FOOT, len(rows))
    body = [title(name), say(sentence), box(1260, 236, 660, 768, 'navy')]
    columns = ((96, 330), (446, 420), (906, 330), (1320, 560))
    body += [text(x, 248, w, 'say' + (' w' if x == 1320 else ''), words) for (x, w), words in zip(columns, header)]
    body += [box(0, 304, 1920, 8, 'tint'), *_joints(0, 1920, spots)]
    for (y, height), (what, options, whom, advice) in zip(spots, rows):
        body += [mid(96, y, 330, height, h('m', what)), mid(446, y, 420, height, p('t', options)), mid(906, y, 330, height, p('t', whom)), mid(1320, y, 560, height, h('m w', advice))]
    return body


def scenarios(name, sentence, options, best, recommended):
    """Three options side by side, the one we recommend on navy. options: (letter, heading, text, [(label, value), ...])."""
    body = [title(name), say(sentence)]
    for i, (letter, heading, words, facts) in enumerate(options):
        w = ' w' if i == best else ''
        lines = [text(34, 26, 200, 'n' + w, letter), text(200, 40, 340, 't r w', recommended) if w else '', head(36, 166, 510, 'h' + w, heading), text(36, 220, 510, 't' + w, words)]
        for k, (label, value) in enumerate(facts):
            y = 728 - 116 * (len(facts) - k)
            lines += [box(36, y, 496, 2, 'half'), text(36, y + 16, 500, 's' + w, label), text(36, y + 50, 500, 't b' + (w or ' v'), value)]
        body.append(box(96 + 580 * i, 248, 568, 728, 'navy' if w else 'tint', *lines))
    return body


def scenario(letter, name, sentence, blocks, facts):
    """One option in depth: the same page for each of them. blocks: (heading, [three lines]). facts: (label, value)."""
    rows = _rows(0, 800, len(blocks))
    body = [box(0, 0, 700, FOOT, 'navy'), title(name, 570, white=True), text(96, 236, 540, 'say w', sentence), text(78, 548, 600, 'big', letter), box(700, 800, 1220, 204, 'tint'), *_joints(700, 1220, rows)]
    for (y, height), (heading, lines) in zip(rows, blocks):
        body += [mid(776, y, 330, height, h('h', heading)), mid(1130, y, 740, height, *(p('t', line, 8 if i else 0) for i, line in enumerate(lines)))]
    for i, (label, value) in enumerate(facts):
        body.append(mid(776 + 370 * i, 800, 350, 204, p('t', label), p('l b v', value, 4)))
    return body


def risks(name, sentence, rows):
    """Six risks, and what we do about each in the white window. rows: (risk, text, answer)."""
    body = [title(name), say(sentence)]
    for i, (risk, words, answer) in enumerate(rows):
        body.append(box(96 + 580 * (i % 3), 248 + 370 * (i // 3), 568, 358, 'tint', head(36, 28, 510, 'h', risk), text(36, 80, 510, 't', words),
                        mid(16, 206, 536, 136, p('t b v', answer), paint='white pad20')))
    return body


def next_days(name, sentence, actions, checkpoint):
    """What happens next, dated and owned. actions: (date, action, owner). checkpoint: (label, words)."""
    spots = _rows(236, 872, len(actions))
    body = [title(name), say(sentence), box(0, 236, 1920, 636, 'tint'), box(0, 872, 1920, 132, 'navy')]
    for (y, height), (date, action, owner) in zip(spots, actions):
        body += [box(0, y, 1920, height, 'white'), mid(96, y, 370, height, p('n3', date)), mid(480, y, 900, height, h('m', action)), mid(1420, y, 440, height, p('t', owner))]
    return body + [mid(96, 872, 370, 132, p('say w', checkpoint[0])), mid(480, 872, 1344, 132, p('h b w', checkpoint[1]))]


def takeaways(name, statements):
    """Three sentences to close a part or a meeting."""
    spots = _rows(196, FOOT, len(statements))
    body = [box(0, 196, 300, 808, 'navy'), title(name), *_joints(0, 1920, spots)]
    for i, ((y, height), words) in enumerate(zip(spots, statements)):
        body += [mid(96, y, 180, height, p('n w', i + 1)), mid(376, y, 1448, height, h('xl', words))]
    return body


# ---- To open and to close -----------------------------------------------------------------------------------

def section(number, name, sentence):
    """Opens a new part of a long deck. On a navy page (night=True)."""
    return text(66, 250, 620, 'big', number), text(760, 416, 1100, 'close w', name, 'h1'), text(764, 560, 1060, 'say w', sentence)


def contact(name, step, portrait, person, role, lines):
    """The last page of a deck that is sent: one next step, one person. On a navy page (night=True)."""
    body = [image(96, 80, 282, 97, 'horizontallogo_white', 'The Aha Company'), text(92, 610, 1384, 'close w', name, 'h1'), text(96, 872, 1300, 'say w', step),
            box(1480, 0, 440, FOOT, 'white'), photo(1480, 0, 440, 440, portrait, person), head(1528, 490, 384, 'xl', person), text(1528, 548, 384, 't v', role)]
    return body + [text(1528, 762 + i * 60, 384, 'l v', line) for i, line in enumerate(lines)]


def thank_you(words, lines, address):
    """The last page of a talk, with a code to scan."""
    body = [box(0, 0, 1060, FOOT, 'navy'), image(96, 80, 282, 97, 'horizontallogo_white', 'The Aha Company'), text(90, 540, 940, 'giant w', words, 'h1')]
    body += [text(96, 740 + i * 58, 900, 'say w', line) for i, line in enumerate(lines)]
    return body + [image(1210, 160, 560, 560, 'qr', f'A code that opens {address}'), text(1210, 764, 560, 'xl b v c', address)]


def full_picture(picture, alt, name, words):
    """One picture, with its caption on white."""
    return photo(0, 0, 1920, FOOT, picture, alt), box(0, 780, 960, 224, 'white', head(96, 44, 820, 'xl', name), text(96, 116, 820, 't', words))


def blank(name, sentence):
    """The places of a page, to draw a new one."""
    body = [box(96 + i * 146.67, 0, 114.67, FOOT, 'tint') for i in range(12)]
    for y, up in ((64, 6), (148, 6), (236, 6), (976, -38)):
        body += [box(0, y, 1920, 2, 'half'), text(1624, y + up, 200, 's r', f'y {y}')]
    return body + [title(name, 1500), say(sentence, w=1500)]
