"""The first six pages of the master deck: how to choose a page, the colors, the words, the logos.
They are about the deck itself: a deck you make does not need them."""
from kit import *

# The families of pages, for the index: (name, [(page id, short name), ...])
FAMILIES = [
    (('To<br>introduce<br>ourselves', 'Pour se<br>présenter'), [('cover', 'Cover', 'Couverture'), ('who-we-are', 'Who we are', 'Qui nous sommes'), ('what-we-build', 'What we build', 'Notre offre'), ('four-cases', 'Four cases', 'Quatre projets'),
        ('one-case', 'One case', 'Un projet'), ('three-points', 'Three points', 'Trois points'), ('how-we-work', 'How we work', 'Notre méthode'), ('people', 'The people', 'L’équipe'), ('networks', 'Networks', 'Réseaux'), ('quote', 'Client quote', 'Citation')]),
    (('To make<br>the case', 'Pour<br>convaincre'), [('problem', 'The problem', 'Le problème'), ('figure', 'One figure', 'Un chiffre'), ('four-reasons', 'Four reasons', 'Quatre raisons'), ('two-audiences', 'Two audiences', 'Deux publics'),
        ('before-after', 'Before, after', 'Avant, après'), ('chart', 'Chart', 'Graphique'), ('comparison', 'Comparison', 'Comparaison'), ('three-offers', 'Three offers', 'Trois offres')]),
    (('To<br>explain', 'Pour<br>expliquer'), [('flow', 'Flow', 'Flux'), ('six-steps', 'Six steps', 'Six étapes'), ('today-target', 'Today, target', 'Avant, demain'), ('scope', 'Scope', 'Périmètre'),
        ('architecture', 'Architecture', 'Architecture'), ('sequence', 'Sequence', 'Séquence'), ('day', 'One day', 'Une journée'), ('fact-sheet', 'Fact sheet', 'Fiche'), ('glossary', 'Glossary', 'Glossaire')]),
    (('To run<br>a project', 'Pour<br>piloter'), [('agenda', 'Agenda', 'Ordre du jour'), ('objectives', 'Objectives', 'Objectifs'), ('roadmap', 'Roadmap', 'Trois étapes'), ('gantt', 'Plan', 'Planning'), ('status', 'Status', 'Avancement'),
        ('decisions', 'Decisions', 'Décisions'), ('scenarios', 'Scenarios', 'Scénarios'), ('scenario-a', 'One scenario', 'Un scénario'), ('risks', 'Risks', 'Risques'), ('next-30-days', 'Next 30 days', 'Les 30 jours'), ('takeaways', 'Takeaways', 'À retenir')]),
    (('To open<br>and close', 'Pour ouvrir,<br>conclure'), [('section', 'Section', 'Intercalaire'), ('contact', 'Contact', 'Contact'), ('thank-you', 'Thank you', 'Merci'), ('full-picture', 'Full picture', 'Image pleine'), ('blank', 'Blank page', 'Page vierge')]),
]
NUMBERS = {}  # page id: its number in the master deck
_n = 7
for _, _pages in FAMILIES:
    for _id, *_ in _pages:
        NUMBERS[_id] = _n
        _n += 3 if _id == 'scenario-a' else 1  # scenarios B and C follow, on the same pattern

ACROSS, DOWN, WIDE, HIGH = 249.6, 194, 230.4, 129.6  # the small pages of the index


def index(families, top, L):
    """Small pages with their number and their name, seven in a row. The pictures come from index.py."""
    body, i = [], 0
    for names, pages in families:
        x, y = 96 + ACROSS * (i % 7), top + DOWN * (i // 7)
        body.append(mid(x, y, WIDE, HIGH, p('t b w', L(*names)), paint='navy pad20'))
        i += 1
        for id, english, french_ in pages:
            x, y = 96 + ACROSS * (i % 7), top + DOWN * (i // 7)
            body.append(f'<div class="a" style="{place(x, y, WIDE, HIGH)};border:2px solid #C9CED6"></div>')
            body.append(f'<p class="a s" style="{place(x, y + HIGH + 6, WIDE + 12)}"><a href="#{id}"><b>{NUMBERS[id]}</b> {L(english, french_)}</a></p>')
            i += 1
    return body


EXAMPLE = ('M203 82V22H249V33H217V71H250V82ZM216 57V46H245V57ZM254 82 275 55 275 62 255 36H270L282 53L277 53L290 36H304L284 62L284 55L305 82H289L276 64L282 64L269 82ZM339 82V73L339 71V55Q339 50 336 48Q333 46 328 46Q324 46 321 47Q317 48 315 50L310 41Q314 38 319 37Q324 35 330 35Q340 35 346 40Q352 45 352 56V82ZM325 83Q320 83 316 81Q312 79 310 76Q308 73 308 69Q308 65 310 61Q312 58 317 57Q321 55 328 55H340V63H329Q325 63 323 64Q321 66 321 68Q321 71 323 72Q325 74 329 74Q332 74 335 72Q337 71 339 67L341 74Q339 78 335 80Q331 83 325 83ZM364 82V36H377V48L375 45Q377 40 381 38Q386 35 391 35Q398 35 403 38Q407 41 409 48L404 47Q407 41 412 38Q417 35 423 35Q429 35 433 37Q437 39 440 44Q442 48 442 56V82H429V58Q429 52 427 49Q424 47 420 47Q417 47 415 48Q412 49 411 52Q410 55 410 59V82H397V58Q397 52 394 49Q392 47 388 47Q385 47 382 48Q380 49 379 52Q378 55 378 59V82ZM482 83Q476 83 471 80Q467 78 465 72Q462 67 462 59Q462 51 464 45Q467 40 471 38Q476 35 482 35Q488 35 493 38Q499 41 502 46Q505 52 505 59Q505 66 502 71Q499 77 493 80Q488 83 482 83ZM454 99V36H467V45L467 59L468 73V99ZM479 72Q483 72 485 70Q488 69 490 66Q491 63 491 59Q491 55 490 52Q488 49 485 48Q483 46 479 46Q476 46 473 48Q471 49 469 52Q468 55 468 59Q468 63 469 66Q471 69 473 70Q476 72 479 72ZM514 82V18H527V82ZM563 83Q555 83 549 80Q543 76 539 71Q536 66 536 59Q536 52 539 47Q543 41 548 38Q554 35 561 35Q568 35 573 38Q579 41 582 46Q585 52 585 59Q585 60 585 61Q585 62 585 63H547V55H578L572 57Q572 54 571 51Q569 48 567 47Q564 45 561 45Q557 45 555 47Q552 48 551 51Q549 54 549 57V59Q549 63 551 66Q553 69 556 70Q559 72 563 72Q567 72 569 71Q572 70 575 67L582 75Q578 79 574 81Q569 83 563 83Z\n'
           'M203 172V112H233Q244 112 250 116Q255 120 255 127Q255 132 253 136Q251 139 247 141Q243 143 237 143L239 139Q245 139 249 141Q253 143 256 147Q258 150 258 156Q258 163 252 168Q246 172 234 172ZM217 162H233Q239 162 241 160Q244 158 244 154Q244 150 241 148Q239 147 233 147H216V136H231Q236 136 239 135Q241 133 241 129Q241 126 239 124Q236 122 231 122H217ZM296 172V163L296 161V145Q296 140 293 138Q290 136 285 136Q281 136 278 137Q274 138 271 140L267 131Q270 128 276 127Q281 125 287 125Q297 125 303 130Q309 135 309 146V172ZM282 173Q277 173 273 171Q269 169 267 166Q265 163 265 159Q265 155 267 151Q269 148 273 147Q278 145 285 145H297V153H286Q282 153 280 154Q278 156 278 158Q278 161 280 162Q282 164 286 164Q289 164 292 162Q294 161 296 157L298 164Q296 168 292 170Q288 173 282 173ZM321 172V126H334V139L331 135Q334 130 339 128Q343 125 349 125Q355 125 359 127Q363 129 366 134Q368 138 368 146V172H355V148Q355 142 352 139Q350 137 346 137Q342 137 340 138Q337 139 336 142Q334 145 334 149V172ZM392 163 392 146 413 126H429L409 147L402 153ZM380 172V108H394V172ZM415 172 399 153 408 142 431 172Z')


def example(x, y, w, mark, name, alt, skew=''):
    """The logo of a bank that does not exist, to show the rules."""
    first, second = EXAMPLE.split('\n')
    return (f'<svg class="a" aria-label="{alt}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 590 190" width="{w}" height="{w * 190 / 590:.0f}" style="{place(x, y, w, round(w * 190 / 590))}"{skew}>'
            f'<path d="M0 95A80 80 0 0 1 160 95Z" fill="{mark}"/><path d="M0 107H160V127H0ZM20 139H140V157H20Z" fill="{name}"/><path d="{first}" fill="{name}"/><path d="{second}" fill="{name}"/></svg>')


def add(deck, L):
    from layouts import cover
    deck.part(L('How to use this deck.', 'Le mode d’emploi.'))
    deck.page('library', L('Master deck', 'Deck maître'), *cover(
        L('The pages of<br>every Aha deck', 'Les pages de<br>tous les decks Aha'),
        L('Choose the page that says what you need to say,<br>copy it, and replace the words in brackets.', 'Choisissez la page qui dit ce que vous avez à dire,<br>copiez-la, et remplacez les mots entre crochets.'),
        L('December 2026', 'Décembre 2026')), night=True, notes=L('The notes of each page say when to use it.', 'Les notes de chaque page disent quand s’en servir.'))
    deck.page('index-1', 'Index', title(L('To introduce ourselves, to make the case', 'Pour se présenter, pour convaincre')), say(L('Choose a page by eye. Its number is its place in this deck.', 'Choisissez une page à l’œil. Son numéro est sa place dans ce deck.')),
              image(96, 300, 1728, 582, L('index-1-en', 'index-1-fr'), L('Small pictures of pages 7 to 24', 'Vignettes des pages 7 à 24')), *index(FAMILIES[:2], 300, L), notes=L('In the PDF, a click on a name opens its page.', 'Dans le PDF, un clic sur un nom ouvre sa page.'))
    deck.page('index-2', 'Index', title(L('To explain, to run a project, to open and close', 'Pour expliquer, pour piloter, pour conclure')),
              image(96, 192, 1728, 776, L('index-2-en', 'index-2-fr'), L('Small pictures of pages 25 to 51', 'Vignettes des pages 25 à 51')), *index(FAMILIES[2:], 192, L), notes=L('Pages 41 to 43 are the same page, once for each scenario.', 'Les pages 41 à 43 sont la même page, une par scénario.'))
    deck.page('colors', L('Colors', 'Couleurs'), *colors(L), notes=L('The full palette of the brand is in the README of the repository. The illustrated deck for talks uses more of it.', 'La palette complète de la marque est dans le README du dépôt. Le deck illustré des conférences en utilise davantage.'))
    deck.page('words', L('Words and places', 'Mots et places'), *words(L), notes=L('Font files: Google Fonts, Space Grotesk and Spectral.', 'Fichiers des polices : Google Fonts, Space Grotesk et Spectral.'))
    deck.page('client-logos', L('Client logos', 'Logos des clients'), *client_logos(L), notes=L('Ask the client’s communication team for the file and for its rules. This logo is made up.', 'Demandez le fichier et ses règles à l’équipe communication du client. Ce logo-ci est inventé.'))


def colors(L):
    body = [title(L('One family of blue, and one green dot', 'Une famille de bleus, et un point vert')), say(L('A page keeps some white. Its one navy field holds what the reader must remember.', 'Une page garde du blanc. Son seul champ bleu porte ce que le lecteur doit retenir.')),
            box(0, 236, 960, 540, 'navy'), box(960, 236, 960, 540, 'tint'),
            head(96, 280, 800, 'xl w', L('Deep Blue', 'Deep Blue')), text(96, 342, 800, 'l w', '#1A3B60'),
            text(96, 560, 780, 'l w', L('One field per page, and its shape changes<br>from one page to the next. Titles and headings<br>use it too.', 'Un champ par page, dont la forme change<br>d’une page à l’autre. Les titres aussi<br>sont de ce bleu.')),
            head(1040, 280, 800, 'xl', L('Blue 10 %', 'Blue 10 %')), text(1040, 342, 800, 'l', '#E8EBEF'),
            text(1040, 560, 780, 'l', L('The band at the foot of every page,<br>and what comes second. Text is Ink #14181D,<br>notes are Slate #3C4753.', 'Le bandeau en bas de chaque page,<br>et ce qui vient en second. Texte en Ink<br>#14181D, notes en Slate #3C4753.')),
            text(96, 842, 700, 'l', L('A status is a word and its mark.<br>Green #47A019 is for what is live.', 'Un statut, c’est un mot et sa marque.<br>Vert #47A019 : ce qui est en production.'))]
    for i, (kind, words_) in enumerate((('live', L('Live', 'En production')), ('progress', L('In progress', 'En cours')), ('todo', L('To do', 'À faire')), ('decide', L('To decide', 'À décider')))):
        body.append(status(1040 + (i % 2) * 420, 842 + 58 * (i // 2), kind, words_, w=400))
    return body


def words(L):
    rows = [(110, h('title', L('The title', 'Le titre')), L('Space Grotesk bold, 64 on 72.<br>Always at the same place.', 'Space Grotesk gras, 64 sur 72.<br>Toujours à la même place.')),
            (92, p('say', L('One sentence', 'Une phrase')), L('Spectral, 38 on 50. One per page,<br>and it adds something to the title.', 'Spectral, 38 sur 50. Une par page,<br>et elle ajoute quelque chose au titre.')),
            (92, h('xl', L('A heading', 'Un intertitre')), L('Space Grotesk bold, 48 or 36.', 'Space Grotesk gras, 48 ou 36.')),
            (92, p('t', L('The text', 'Le texte')), L('Space Grotesk, 33 or 28. A page carries<br>25 to 110 words.', 'Space Grotesk, 33 ou 28. Une page porte<br>25 à 110 mots.')),
            (92, p('s', L('A note', 'Une note')), L('24 on 32. Nothing is smaller.', '24 sur 32. Rien n’est plus petit.')),
            (116, p('n', '1 2 3'), L('Spectral, 124, 76 or 52, for a sequence<br>or a figure.', 'Spectral, 124, 76 ou 52, pour une suite<br>ou un chiffre.'))]
    body, y = [title(L('Two typefaces, always at the same places', 'Deux polices, toujours aux mêmes places')), box(1240, 236, 680, 768, 'navy')], 216
    for height, sample, note in rows:
        body += [mid(96, y, 440, height + 24, sample), mid(560, y, 650, height + 24, p('t', note))]
        y += height + 27
    k, x0, y0 = .30, 1292, 330  # a page at 30 %
    line = lambda x, y_, w, h_, paint: box(x0 + x * k, y0 + y_ * k, w * k, h_ * k, paint)
    body += [box(x0, y0, 576, 324, 'white'), line(96, 64, 1100, 60, 'navy'), line(96, 158, 760, 28, 'half'), line(0, 248, 1920, 756, 'tint'), line(0, 1004, 1920, 76, 'half')]
    places = L([('Margins', '96'), ('Title', 'y 64'), ('Sentence', 'y 148'), ('Content', 'y 236 to 976'), ('Band', 'y 1004')], [('Marges', '96'), ('Titre', 'y 64'), ('Phrase', 'y 148'), ('Contenu', 'y 236 à 976'), ('Bandeau', 'y 1004')])
    for i, (what, where) in enumerate(places):
        body += [text(1292, 700 + i * 50, 280, 't w', what), text(1580, 700 + i * 50, 300, 't b w', where)]
    return body


def client_logos(L):
    red, dark, navy = '#D9482B', '#12463F', '#1A3B60'
    logo_ = L('Logo of an invented bank', 'Logo d’une banque inventée')
    body = [title(L('A client’s logo keeps its own colors', 'Le logo d’un client garde ses couleurs')), say(L('The official file, on white, with room around it. Most brand teams accept nothing else.', 'Le fichier officiel, sur du blanc, avec de l’air autour. Peu d’équipes de marque acceptent autre chose.')),
            box(0, 236, 1920, 768, 'tint'), box(96, 276, 936, 688, 'white'), example(284, 440, 560, red, dark, logo_),
            text(140, 830, 850, 't b v', L('What we do on every page', 'Ce que nous faisons sur chaque page')), text(140, 870, 850, 't', L('Its colors, on white', 'Ses couleurs, sur du blanc')),
            box(1040, 276, 784, 336, 'navy'), example(1232, 330, 400, '#FFFFFF', '#FFFFFF', logo_), text(1084, 512, 700, 't w', L('In one color, only if the client agrees<br>in writing, for this use', 'En une seule couleur, seulement avec<br>l’accord écrit du client, pour cet usage'))]
    for x, w, paint, mark, name, note in ((1040, 256, 'navy', red, dark, L('Not on a color', 'Pas sur du bleu')), (1304, 256, 'white', '#47A019', '#47A019', L('Not repainted', 'Pas repeint')), (1568, 256, 'white', red, dark, L('Not stretched', 'Pas étiré'))):
        body.append(box(x, 620, w, 250, paint))
        art = example(x + 38, 716, 180, mark, name, logo_)
        if x == 1568:
            art = art.replace('viewBox', 'preserveAspectRatio="none" viewBox').replace(f'height="{180 * 190 / 590:.0f}"', 'height="118"').replace(f'height:{round(180 * 190 / 590)}px', 'height:118px').replace('top:716px', 'top:686px')
        body += [art, text(x, 890, w, 't c', note)]
    return body
