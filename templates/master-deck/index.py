"""Draw the small pictures of the index again, after a change in the master deck.

    python3 master.py en && python3 preview.py && python3 index.py en
    python3 master.py en && python3 preview.py      (once more, to show them)
"""
import sys
from pathlib import Path

from PIL import Image

from guide import ACROSS, DOWN, FAMILIES, HIGH, WIDE

SCALE = 1.5


def light(image):
    """The same picture in 256 colors. Those of the brand stay exact, even the green of the live dots, which is rare."""
    brand = [(255, 255, 255), (232, 235, 239), (26, 59, 96), (71, 160, 25)]
    colors = image.quantize(248, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).getpalette()[:248 * 3]
    for back in brand[:2]:
        for share in (1, .75, .5, .25):
            colors += [round(green * share + other * (1 - share)) for green, other in zip(brand[3], back)]
    palette = Image.new('P', (1, 1))
    palette.putpalette(colors)
    sample = Image.new('RGB', (4, 1))
    sample.putdata(brand)
    sample = sample.quantize(palette=palette, dither=Image.Dither.NONE)
    for i, exact in enumerate(brand):
        place = sample.getpixel((i, 0)) * 3
        colors[place:place + 3] = exact
    few = image.quantize(palette=palette, dither=Image.Dither.NONE)
    few.putpalette(colors)
    return few


language = sys.argv[1] if sys.argv[1:] else 'en'
pages = {file.stem[3:]: file for file in Path('preview').glob('*.png')}
for number, families in ((1, FAMILIES[:2]), (2, FAMILIES[2:])):
    cells = [id for _, group in families for id in [None] + [id for id, *_ in group]]
    rows = -(-len(cells) // 7)
    sheet = Image.new('RGB', (round(1728 * SCALE), round(DOWN * rows * SCALE)), 'white')
    for i, id in enumerate(cells):
        if id:
            small = Image.open(pages[id]).convert('RGB').resize((round(WIDE * SCALE), round(HIGH * SCALE)), Image.LANCZOS)
            sheet.paste(small, (round(i % 7 * ACROSS * SCALE), round(i // 7 * DOWN * SCALE)))
    light(sheet).save(f'assets/index-{number}-{language}.png', optimize=True)
    print(f'assets/index-{number}-{language}.png', sheet.size)
