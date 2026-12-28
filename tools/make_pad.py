#!/usr/bin/env python3
"""Build the phone controller page, docs/pad.html, from tools/pad.html.

The controller finds the game the same way two sisters find each other, so it borrows that code (and the button
pictures) straight out of the game instead of keeping a second copy. tools/make_shared_page.py runs this.

    python3 tools/make_pad.py [game.html [out.html]]
"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def cut(src, start, end, keep_end=False):
    if src.count(start) != 1: sys.exit(f'expected once, found {src.count(start)}: {start!r}')
    i = src.index(start); j = src.find(end, i + len(start))
    if j < 0: sys.exit(f'no end for {start!r}: {end!r}')
    return src[i:j + (len(end) if keep_end else 0)]

def line(src, start):
    return cut(src, start, '\n') + '\n'

def make(game, out):
    src = open(game, encoding='utf-8').read()
    if "CO_ROOM = 'eva-wood-'" not in src or 'const PAD_V = 1;' not in src: sys.exit('the game and the controller no longer agree')
    parts = [line(src, 'const CO_ABC = '), line(src, 'const CO_ICE = '), line(src, 'const CO_MEET = '), line(src, 'const coDraw = '), line(src, 'const coCode = '),
             line(src, 'const coShow = '), line(src, 'const coNow = '), line(src, 'const coRead = '),
             cut(src, 'const MEET = {', '/* ---------------- the long way round'),
             cut(src, 'const RND_TEST = ', 'function coHear('),
             cut(src, 'async function coRoads(', '\nconst CO_WHY = '),
             cut(src, 'const TICON = {', '\n};', True) + '\n',
             cut(src, '/* PITCH-BEGIN */', '/* PITCH-END */', True) + '\n']
    code = '\n'.join(p.rstrip('\n') for p in parts)
    for a, b in (('Found her! Opening the way\\u2026', 'Found it! Connecting\\u2026'),
                 ('Her game has not answered yet. Is it open on her screen? Knocking again\\u2026', 'The game has not answered yet. Is \\u201cPlay on the TV\\u201d showing? Trying again\\u2026'),
                 ('The short way is blocked. Taking the long way round\\u2026 (up to half a minute)', 'The direct way is blocked. Trying another way\\u2026 (up to half a minute)')):
        if code.count(a) != 1: sys.exit(f'the words have changed: {a}')
        code = code.replace(a, b)
    page = open(os.path.join(ROOT, 'tools', 'pad.html'), encoding='utf-8').read()
    if page.count('/*FROM-GAME*/') != 1: sys.exit('no place for the borrowed code')
    open(out, 'w', encoding='utf-8').write(page.replace('/*FROM-GAME*/', code))
    print(out, len(page) + len(code), 'bytes')

if __name__ == '__main__':
    a = sys.argv[1:]
    make(a[0] if a else os.path.join(ROOT, 'index.html'), a[1] if len(a) > 1 else os.path.join(ROOT, 'docs', 'pad.html'))
