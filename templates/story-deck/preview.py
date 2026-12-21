"""Print a story deck to PDF, take a picture of every page, and list what looks wrong.

    python3 preview.py [project] [deck.pdf] [--before]

The pictures go in preview/. Nothing moves and every click is done. With --before, there is no PDF, and
preview-before/ shows the pages as they are before the first click.
It needs Playwright: pip install playwright && playwright install chromium.
Fonts come from Google Fonts. Where Google is out of reach, install them next to this file:
npm i @fontsource/space-grotesk @fontsource/spectral @fontsource/press-start-2p
A picture that Claude Slides calls /_blob/ID is read from assets/ID.
"""
import json
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
NPM_FONTS = HERE / 'node_modules' / '@fontsource'

# What Claude Slides does by default, then one page of paper per slide.
BASE = '''
html, body, h1, h2, h3, p, ul, ol {margin: 0}
svg, img {display: block}
aside {display: none}
table {border-collapse: collapse}
th, td {padding: .35em .6em; text-align: left; border-bottom: 1px solid #0002}
section {position: relative; box-sizing: border-box; width: 1920px; height: 1080px; overflow: hidden; break-inside: avoid}
section + section {break-before: page}
* {animation: none !important; transition: none !important; print-color-adjust: exact}
@page {size: 1920px 1080px; margin: 0}
'''

# Boxes of the words themselves, trimmed to the height of the letters: they keep 12 px between them.
CHECK = '''() => {
  const found = [];
  for (const font of new Set([...document.querySelectorAll('p, h2')].map(e => getComputedStyle(e).fontFamily.split(',')[0])))
    if (![...document.fonts].some(f => f.family.replace(/"/g, '') === font.replace(/"/g, '') && f.status === 'loaded')) found.push(`font not loaded: ${font}`);
  for (const image of document.images) if (!image.naturalWidth) found.push(`picture missing: ${image.getAttribute('src')}`);
  for (const slide of document.querySelectorAll('section')) {
    const origin = slide.getBoundingClientRect(), say = text => found.push(`${slide.id}: ${text}`);
    const all = [...slide.querySelectorAll('h1, h2, h3, p, li, td, th')].filter(e => e.innerText.trim()).map(e => {
      const range = document.createRange(), size = parseFloat(getComputedStyle(e).fontSize);
      range.selectNodeContents(e);
      const box = range.getBoundingClientRect();
      return {parent: e.parentElement, name: `"${e.innerText.trim().replace(/\\s+/g, ' ').slice(0, 40)}"`, size, sky: e.parentElement === slide && !e.matches('.giant, .block'),
              left: box.left - origin.left, right: box.right - origin.left, top: box.top - origin.top + size / 4, foot: box.bottom - origin.top - size / 4};
    });
    all.forEach((a, i) => {
      if (a.size < 24) say(`${a.name} is under 24 px`);
      if (a.left < 40 || a.right > 1880 || a.top < 40 || a.foot > 1040) say(`${a.name} runs off the slide`);
      if (a.sky && a.top < 836 && a.foot > 844) say(`${a.name} crosses the floor`);
      for (const b of all.slice(i + 1))
        if ((a.sky || a.parent !== b.parent) && Math.min(a.right, b.right) - Math.max(a.left, b.left) > 6 && Math.min(a.foot, b.foot) - Math.max(a.top, b.top) > -12)
          say(`${a.name} touches ${b.name}`);
    });
  }
  return found;
}'''


def fonts(faces):
    """The fonts of the deck, from npm if they are installed here, else from Google Fonts."""
    if not NPM_FONTS.exists():
        return ''.join(f'<link rel="stylesheet" href="{face["href"]}">' for face in faces.values())
    rules = []
    for file in sorted(NPM_FONTS.glob('*/files/*.woff2')):
        font = re.fullmatch(r'(.+)-latin-(\d+)-(normal|italic)', file.stem)
        if font and font[1] in faces:
            rules.append(f'@font-face {{font-family: "{faces[font[1]]["family"]}"; font-weight: {font[2]}; font-style: {font[3]}; src: url({file.as_uri()})}}')
    return f'<style>{"".join(rules)}</style>'


def main(project='project', pdf='deck.pdf', before=False):
    project, pictures = Path(project), Path('preview-before' if before else 'preview')
    deck = json.loads((project / 'deck.json').read_text(encoding='utf-8'))
    slides = ''.join((project / 'slides' / f'{id}.html').read_text(encoding='utf-8') for id in deck['order'])
    slides = slides.replace('/_blob/', f'{Path("assets").resolve().as_uri()}/')
    page = Path('preview.html')
    page.write_text(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{deck["title"]}</title>{fonts(deck["faces"])}'
                    f'<style>{BASE}{(project / "deck.css").read_text(encoding="utf-8")}</style></head><body>{slides}</body></html>', encoding='utf-8')
    pictures.mkdir(exist_ok=True)
    for old in pictures.glob('*.png'):
        old.unlink()
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        view = browser.new_page(viewport={'width': 1920, 'height': 1080})
        view.goto(page.resolve().as_uri(), wait_until='networkidle')
        if not before:
            view.evaluate('document.querySelectorAll(".fragment").forEach(e => e.classList.add("visible"))')
        view.evaluate('document.fonts.ready')
        problems = view.evaluate(CHECK)
        for i, slide in enumerate(view.query_selector_all('section'), 1):
            slide.screenshot(path=pictures / f'{i:02d}-{slide.get_attribute("id")}.png')
        if not before:
            view.pdf(path=pdf, prefer_css_page_size=True, print_background=True)
        browser.close()
    page.unlink()
    print('\n'.join(problems) or 'nothing to fix')
    print(f'{len(deck["order"])} pictures in {pictures}/' + ('' if before else f', and {pdf}'))


if __name__ == '__main__':
    main(*[argument for argument in sys.argv[1:] if argument != '--before'], before='--before' in sys.argv)
