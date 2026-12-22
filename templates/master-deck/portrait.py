"""Prepare a portrait for the page of the team: a square, in black and white, with the same contrast for everybody.

    python3 portrait.py enzo-soyer.webp enzo [across] [down] [size]

across and down place the middle of the square, size is its side, all as a share of the width of the photo
(0.5 0.45 0.9 if you leave them out). The portraits of the team are on https://theaha.co, in /images/team/.
"""
import sys

from PIL import Image, ImageOps

photo, name, *place = sys.argv[1:]
across, down, size = (list(map(float, place)) + [.5, .45, .9][len(place):])
image = Image.open(photo).convert('RGB')
side = min(size * image.width, image.width, image.height)
left = min(max(across * image.width - side / 2, 0), image.width - side)
top = min(max(down * image.width - side / 2, 0), image.height - side)
square = image.crop((round(left), round(top), round(left + side), round(top + side))).resize((490, 490), Image.LANCZOS)
ImageOps.autocontrast(ImageOps.grayscale(square), cutoff=1).save(f'assets/{name}.jpg', quality=88)
print(f'assets/{name}.jpg')
