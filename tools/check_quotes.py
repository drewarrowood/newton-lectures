#!/usr/bin/env python3
"""Check every double-quoted passage in the lectures against the fetched sources.

Each quotation is split at ellipses into fragments; each fragment of 3+ words is
normalised (case, long s, f/s OCR confusion, ligatures, diacritics, punctuation,
line-break hyphens) and searched for in the normalised corpus. Fragments not
found exactly are re-tried with a fuzzy window match and reported for manual
review. Output: tools/quote-check-report.md
"""
import re, sys, glob, os, unicodedata, difflib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = sorted(glob.glob(os.path.join(ROOT, 'sources', '*.txt')) + glob.glob(os.path.join(ROOT, 'sources', '*.json')))
EXTRA = [
    '/workspace/leibniz-lectures/lectures/2026-12-05-07-fictiones.md',
    '/workspace/newton-leibniz-infinitesimals/newton.md',
    '/workspace/newton-leibniz-infinitesimals/notes.md',
    '/workspace/newton-leibniz-infinitesimals/Infinitesimals.lean',
    '/workspace/newton-lean-central-force/NewtonCentralForce/Principia.lean',
    os.path.join(ROOT, 'lean', 'NewtonTriangles.lean'),
    os.path.join(ROOT, 'lean', 'compile-output.txt'),
]

def norm(s):
    s = s.replace('ſ', 's').replace('ﬁ', 'fi').replace('ﬂ', 'fl').replace('ﬀ', 'ff')
    s = s.replace('æ', 'ae').replace('Æ', 'ae').replace('œ', 'oe').replace('Œ', 'oe')
    s = re.sub(r'-\s*\n\s*', '', s)            # line-break hyphens
    s = re.sub(r'<\d+>', ' ', s)               # Newton Project page markers
    s = re.sub(r'\[p\. \d+\]', ' ', s)        # Wikisource page markers
    s = s.replace('{', '').replace('}', '')    # editorial braces
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c))
    s = s.lower().replace('f', 's')            # OCR f/long-s confusion
    s = s.replace('u', 'v')                    # u/v
    s = re.sub(r'[^a-z0-9]+', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()

corpus_parts = []
for f in SRC + [e for e in EXTRA if os.path.exists(e)]:
    corpus_parts.append(norm(open(f, encoding='utf-8', errors='replace').read()))
corpus = ' | '.join(corpus_parts)
words = corpus.split(' ')

QUOTE = re.compile(r'"([^"\n]{12,}?)"')
def fragments(q):
    for frag in re.split(r'…|\.\.\.', q):
        frag = re.sub(r'\[[^\]]*\]', ' ', frag)   # drop editorial brackets
        n = norm(frag)
        if len(n.split()) >= 3:
            yield frag.strip(), n

from collections import defaultdict
pos = defaultdict(list)
_off = 0
for w in words:
    pos[w].append(_off)
    _off += len(w) + 1

def fuzzy(n):
    """best similarity of n against corpus windows anchored on its rarest words"""
    toks = [t for t in set(n.split()) if len(t) > 3] or n.split()
    anchors = sorted(toks, key=lambda t: len(pos.get(t, ())) or 10**9)[:3]
    best = 0.0
    L = len(n)
    for a in anchors:
        occ = pos.get(a, [])
        if not occ or len(occ) > 300:
            continue
        rel = n.find(a)
        for o in occ:
            s = max(0, o - rel - 15)
            win = corpus[s: s + L + 30]
            sm = difflib.SequenceMatcher(None, n, win, autojunk=False)
            m = sum(b.size for b in sm.get_matching_blocks())
            best = max(best, m / L)
            if best > 0.97:
                return best
    return best

lectures = sorted(glob.glob(os.path.join(ROOT, '2026-12-05-*.md')))
rows, total, exact, near, miss = [], 0, 0, 0, 0
for L in lectures:
    text = open(L, encoding='utf-8').read()
    # skip code blocks
    text = re.sub(r'```.*?```', '', text, flags=re.S)
    for q in QUOTE.findall(text):
        for raw, n in fragments(q):
            total += 1
            if n in corpus:
                exact += 1; continue
            r = fuzzy(n)
            status = 'near' if r >= 0.85 else 'MISS'
            if status == 'near': near += 1
            else: miss += 1
            rows.append((os.path.basename(L), status, round(r, 2), raw[:160]))

with open(os.path.join(ROOT, 'tools', 'quote-check-report.md'), 'w') as out:
    out.write(f'# Quotation check\n\nFragments checked: {total}. Exact (normalised) matches: {exact}. Near matches (OCR-level differences, ratio >= 0.85): {near}. Not matched: {miss}.\n\n')
    out.write('| Lecture | Status | Ratio | Fragment |\n|---|---|---|---|\n')
    for r in rows:
        out.write('| %s | %s | %s | %s |\n' % (r[0], r[1], r[2], r[3].replace('|', '/')))
print(total, exact, near, miss)
