"""Start a deck from the pages you choose, in the order you want.

    python3 new.py my-deck en cover who-we-are four-cases one-case contact

This writes my-deck.py, with only those pages and only that language. Page names: python3 new.py
A page can be asked for twice. Then: edit the words, python3 my-deck.py && python3 preview.py
"""
import sys
from pathlib import Path

import kit
import layouts

WIDTH = 140


class Call(str):
    """A piece of a page that remembers how it was written."""
    def __new__(cls, name, args, kwargs):
        self = super().__new__(cls, f'<{name}>')
        self.name, self.args, self.kwargs = name, args, kwargs
        return self


def record(function):
    return lambda *args, **kwargs: Call(function.__name__, args, kwargs)


def write(value, indent=0):
    """Python source for a value, one line per item when it is long."""
    if isinstance(value, Call):
        items, ends = [write(v, indent + 4) for v in value.args] + [f'{k}={write(v, indent + 4)}' for k, v in value.kwargs.items()], (value.name + '(', ')')
    elif isinstance(value, (list, tuple)):
        items, ends = [write(v, indent + 4) for v in value], '[]' if isinstance(value, list) else '()'
    else:
        return repr(value)
    line = ends[0] + ', '.join(items) + (',' if isinstance(value, tuple) and len(items) == 1 else '') + ends[1]
    if len(line) + indent <= WIDTH and '\n' not in line:
        return line
    space = '\n' + ' ' * (indent + 4)
    return ends[0] + space + (',' + space).join(items) + ends[1]


def pages(language):
    """Every page of the master deck, as it is written in master.py."""
    kit.logo = layouts.logo = record(kit.logo)
    for name, function in list(vars(layouts).items()):
        if callable(function) and getattr(function, '__module__', '') == 'layouts' and not name.startswith('_'):
            setattr(layouts, name, (lambda f: lambda *a, **k: [record(f)(*a, **k)])(function))
    found = {}
    kit.Deck.page = lambda self, id, name, *body, notes='', night=False: found.update({id: (name, body[0] if body else '', notes, night)})
    sys.argv = ['master.py', language]
    import master  # noqa: F401
    return found


if __name__ == '__main__':
    if len(sys.argv) < 4:
        from guide import FAMILIES
        for names, group in FAMILIES:
            print(names[0].replace('<br>', ' ') + ':', ', '.join(id for id, *_ in group))
        sys.exit('\npython3 new.py my-deck en cover who-we-are contact')
    file, language, chosen = Path(sys.argv[1]).with_suffix('.py'), sys.argv[2], sys.argv[3:]
    if file.exists():
        sys.exit(f'{file} already exists')
    found, used, out = pages(language), {}, []
    unknown = [id for id in chosen if id not in found]
    if unknown:
        sys.exit(f'no page called {", ".join(unknown)}')
    for id in chosen:
        name, call, advice, night = found[id]
        used[id] = used.get(id, 0) + 1
        own = id if used[id] == 1 else f'{id}-{used[id]}'
        out.append(f'# {advice}\ndeck.page({own!r}, {name!r}, *{write(call)}' + (', night=True' if night else '') + ", notes='')\n")
    title = 'The Aha Company - [Title]'
    file.write_text(f'"""{title}"""\nfrom kit import Deck, logo\nfrom layouts import *\n\ndeck = Deck({title!r}, {language!r})\n\n' + '\n'.join(out) + '\nprint(deck.save())\n', encoding='utf-8')
    print(f'{file}: {len(chosen)} pages')
