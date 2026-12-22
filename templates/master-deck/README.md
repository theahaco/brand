# Aha master deck

The template for decks that people read or that we present in a meeting: company introduction, answer to an RFP, workshop, proposal to a bank, an advisory firm or a foundation.

![The pages of the master deck](../../readme/master-deck.png)

[`Aha master deck - EN.pdf`](../Aha%20master%20deck%20-%20EN.pdf) and [`Aha master deck - FR.pdf`](../Aha%20master%20deck%20-%20FR.pdf) show every page: six that explain the style, then forty-five sorted by what you need to say. Page numbers are the same in both. For a talk to people who are not there to buy, use the story deck.

## Make a deck

1. **Choose the pages** in the index of the PDF. A company introduction takes about ten.
2. **Copy this folder next to itself**, for example to `templates/my-deck`, and work in the copy. Don't commit it: this repository is public, and a deck holds client names, logos and faces.
3. **Start the deck** with the pages you want, in the order you want. Two pages that follow each other should not look alike.

   ```bash
   python3 new.py                                                        # the names of the pages
   python3 new.py my-deck en cover who-we-are four-cases one-case contact   # writes my-deck.py; fr for French
   ```

4. **Replace the words in `my-deck.py`**, and everything in brackets. The line above each page says when to use it. A page name can be asked for twice.
5. **Build and look** at every picture in `preview/`.

   ```bash
   python3 my-deck.py       # writes project/, the files of a Claude Slides deck
   python3 preview.py       # writes deck.pdf and preview/, and says what looks wrong
   ```

6. **Open it.** Ask Claude to create a Slides deck from `project/`, or send `deck.pdf`. Slides stores pictures under its own ids: upload the ones of `assets/` that the deck uses, write their ids in `pictures.json` (`{"logomark_blue": "its id", …}`), and run `my-deck.py` again. Once somebody has edited the deck in Slides, change it there: building it again would erase their edits.

`preview.py` needs Playwright, `portrait.py` and `index.py` need Pillow. Their first lines say how to install and use them.

## Client logos

A client's logo keeps its own colors: the official file, on white, with room around it. Every page with logos is drawn for that, with white fields or white windows. Most communication teams accept nothing else.

- Ask the client for the file and for its rules, and check that this use is allowed.
- Crop the file to the drawing, put it in `assets/`, and write `logo('its-file', 'Its name', width, height)` in place of `'[Client logo]'`. Give the logos of a page the same visual weight, not the same width.
- One color only if the client agrees in writing, for this use. White on navy then becomes possible.
- Our own logo follows the rules of the [brand](../../README.md): one color, blue on a light field, white on navy.

## The rules

- **One family of blue.** Deep Blue, white and Blue 10 %. Green is the dot of what is live, and nothing else. No pink, no tan, no gradient, no shadow.
- **One navy field per page**, and it holds what the reader must remember. Its shape changes from one page to the next.
- **What has equal rank gets the same treatment**: same size, same color, same place in its box.
- **The title is always at the same place**, and it says what the page shows. One sentence under it, if it adds something.
- **Few words**: 25 to 110 on a page (a glossary or a page of risks can reach 140), nothing under 24 px. If it does not fit, split the page or cut.
- **The band** is on every page, cover included. It names the section, and the appendix.
- **Photos are in black and white**, and the photo of the team is used once.
- **No small title in capitals above the title**, no decoration, no icon outside the page on how we work.
- **A status is honest**: live, in progress, to do, to decide, each with its mark.

## The files

| File | What it holds |
|---|---|
| `new.py` | starts a deck from the pages you choose |
| `master.py` | the words of every page, in English and in French |
| `layouts.py` | how each page is drawn, one function per page |
| `kit.py` | the pieces: words, boxes, logos, statuses, diagrams |
| `deck.css` | colors and type |
| `preview.py` | the PDF, a picture of each page, and the checks |
| `portrait.py` | square portraits in black and white, for the page of the team |
| `guide.py`, `index.py` | the six first pages of this template, and the small pictures of its index |
| `icons/` | four icons from [Phosphor](https://phosphoricons.com), under the MIT license |

To change the template itself, edit `layouts.py` or `master.py`, then build both languages, draw the index again with `index.py`, and replace the two PDFs.
