# Aha story deck

A template for talks: one floor, one green ball, one drawing per page.

![The pages of the story deck](../../readme/story-deck.png)

Use it for schools, meetups, conferences, hackathons, recruiting and team events. For a bank, a regulator, an RFP answer, or any deck that people read without you, use the Aha master deck.

[`Aha story deck - EN.pdf`](../Aha%20story%20deck%20-%20EN.pdf) shows every page: seven that explain the style, then twenty-two layouts sorted by what you need to say.

## Make a deck

1. **Write the story before you draw.** One line per page: the sentence people should remember, the object that shows it, what is written on it, where the ball is, what a click changes, and the caption on the floor.
2. **Copy this folder next to itself**, for example to `templates/my-talk`. It has to stay inside the repository, because the logos come from `logos/`. Don't commit it: this repository is public.
3. **Edit `story.py`.** Set the title and the footer (event and date), remove the two lines about the guide at the end, delete the pages you don't need, replace the text in brackets, and draw your own objects.
4. **Build and look.**

   ```bash
   python3 story.py                 # writes project/, the files of a Claude Slides deck
   python3 preview.py               # writes deck.pdf and preview/, and says what looks wrong
   python3 preview.py --before      # writes preview-before/, the pages before their first click
   ```

   For a photo or a client logo, upload it to the Slides deck, place it with `photo('ID', …)`, and keep a copy in `assets/ID` for the preview.

5. **Open it.** Ask Claude to create a Slides deck from `project/`, or send `deck.pdf`. Once somebody has edited the deck in Slides, change it there: building it again from `story.py` would erase their edits.

`story.py` needs Python 3.9 and, for the QR code, `pip install qrcode`. `preview.py` needs Playwright. Its first lines say how to install it.

## Find the picture

Say the sentence out loud, then look for an everyday object that does the same thing: it holds, it falls, it opens, it carries.

| The sentence | The object |
|---|---|
| We depended on one client | a table on one leg |
| They lead, we do the work | a tandem |
| You pay, you get it right away | a vending machine |
| Nobody let me in | a closed door, which comes back open later |
| 137 projects rely on us | 137 houses, counted |

If you have to explain the object, it is the wrong one. Light bulbs, rockets, handshakes and puzzles say nothing.

## Draw it

A prop is drawn around (0, 0), the middle of its foot, and grows upwards. `place()` stands it on the floor. This is a whole page:

```python
def umbrella():
    """300 x 320."""
    return line([(0, 0), (0, -310)], DARK_TAN, 14) + path('M-150 -160A150 150 0 0 1 150 -160Z', NAVY)

deck.page(
    'launch-day', 'pink',
    title('It rained<br>on launch day'),
    draw(1100, 330, 600, 510, place(umbrella(), 1400, scale=1.6), alt='An open umbrella'),
    floor='We launched anyway',
    front=[ball(1300, motion='drop')],
    notes='We had planned a party on the roof. (Pause.) So we launched from the kitchen.')
```

## The rules

- **One idea, one object, one caption.** No small title above the title, no bullets, no icons, no rows of cards.
- **Everything stands on the floor**, and the floor is at the same height on every page.
- **The ball means the same thing from start to end**, and you say what it is on the first page. Green belongs to the ball and to what it builds.
- **Words are big and few**: titles from 88 px, nothing under 24 px, 15 to 55 words on a page. The rest is in the notes, because you say it.
- **Words sit on the object they name.** The object carries its label, so nobody has to read a legend.
- **The sky changes** from page to page. Two pages never have the same composition, except when a picture comes back on purpose.
- **A click is for a punchline.** Nothing on the page gives it away before, and the page looks finished after.
- **Drawings tell the truth.** If the title says 137, there are 137 houses.
- **Jokes are about you**, never about a client or somebody in the room. Ask people before you show their name or their face.

## The files

| File | What it holds |
|---|---|
| `story.py` | the pages: this is the one you edit |
| `kit.py` | the page itself: sky, floor, ball, words, shapes |
| `props.py` | the drawings, ready to place |
| `deck.css` | colors, type, and how things move |
| `preview.py` | the PDF, a picture of each page, and the checks |
| `guide.py` | the guide pages of this template |
