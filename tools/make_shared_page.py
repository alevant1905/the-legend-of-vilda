#!/usr/bin/env python3
"""Build docs/index.html, the copy of the game that is safe to share by link.

It is the same game as index.html, without the photograph: the hero has the painted face, and notes in the
code about the real person are left out. Run it after changing index.html:

    python3 tools/make_shared_page.py
"""
import os, re, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = 'https://alevant1905.github.io/the-legend-of-vilda/'
src = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()

def rep(old, new):
    global src
    if src.count(old) != 1: sys.exit(f'expected once, found {src.count(old)}: {old[:80]!r}')
    src = src.replace(old, new)

# ---- no photograph ----
face = re.search(r'const VILDA_FACE_SRC = "(data:image/jpeg;base64,[^"]+)";', src)
if not face: sys.exit('the face image was not found')
src = src.replace(face.group(0), 'const VILDA_FACE_SRC = "";')
rep('  img.src = VILDA_FACE_SRC;\n', '  if (VILDA_FACE_SRC) img.src = VILDA_FACE_SRC;\n')
rep("hoodie: [146, 188, 158], face: 'photo' };", "hoodie: [146, 188, 158], face: 'painted' };")
rep("const FACE_SRC = [['photo', 'Her photo face'], ['painted', 'Painted face']];", "const FACE_SRC = [['painted', 'Painted face']];")
rep("LOOK.face !== 'painted') LOOK.face = 'photo';", "LOOK.face !== 'painted') LOOK.face = 'painted';")
rep("  LOOK.style = VILDA_LOOK.style;\n  LOOK.face = 'photo';\n", "  LOOK.style = VILDA_LOOK.style;\n  LOOK.face = 'painted';\n")

# ---- no notes about the real person ----
ABOUT = re.compile(r"IMG_\d|year-old|\b(her|the user's|real|from the|on the|off the|in the) photo(?!graph(ic|s))|\bher (real|actual) |her face in|her portrait|photo's tones|swim cap|photo face patch|the portrait|photo pixels|photo melts|photoX|child leg|child's feet|child skull", re.I)
out, lines, i = [], src.split('\n'), 0
while i < len(lines):
    s = lines[i].strip()
    if s.startswith('/*') and len(lines[i]) < 1000:            # a block comment that starts the line
        j = i
        while '*/' not in lines[j] and j - i < 60: j += 1
        if '*/' in lines[j]:
            if ABOUT.search('\n'.join(lines[i:j + 1])):
                rest = lines[j].split('*/', 1)[1]
                if rest.strip(): out.append(rest)
            else: out += lines[i:j + 1]
            i = j + 1; continue
    if s.startswith('//'):                                     # a run of line comments goes or stays together
        j = i
        while j < len(lines) and lines[j].strip().startswith('//'): j += 1
        if not ABOUT.search('\n'.join(lines[i:j])): out += lines[i:j]
        i = j; continue
    m = re.search(r'\s// ', lines[i]) if len(lines[i]) < 1000 else None
    if m and ABOUT.search(lines[i][m.start():]): out.append(lines[i][:m.start()].rstrip())
    else: out.append(lines[i])
    i += 1
src = '\n'.join(out)

# ---- how the link looks when it is sent to someone ----
i, j = src.index('<title>'), src.index('</title>') + 8
src = src[:i] + f'''<title>The Legend of Vilda</title>
<meta name="description" content="A forest adventure to play in the browser, on a computer, iPad or iPhone.">
<meta property="og:type" content="website">
<meta property="og:title" content="The Legend of Vilda">
<meta property="og:description" content="A forest adventure to play in the browser, on a computer, iPad or iPhone.">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{URL}preview.jpg">
<meta name="twitter:card" content="summary_large_image">''' + src[j:]

if face.group(1)[200:400] in src: sys.exit('the face image is still there')
docs = os.path.join(ROOT, 'docs'); os.makedirs(docs, exist_ok=True)
open(os.path.join(docs, 'index.html'), 'w', encoding='utf-8').write(src)
open(os.path.join(docs, '.nojekyll'), 'w').close()
for f in ('icon-180.png', 'icon-512.png', 'manifest.webmanifest'): shutil.copy(os.path.join(ROOT, f), docs)
print('docs/index.html', round(len(src) / 1e6, 2), 'MB')
