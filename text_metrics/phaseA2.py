"""phaseA2.py -> reader-burden measures, English book v2.1.1 vs open human-written textbooks, with layout-aware extraction.

Extraction (same rules for all books, thresholds set per book from its own fonts):
  - PyMuPDF text blocks with fonts and sizes; a block is body prose if its main font size is in the book's body band,
    it is not mostly bold, less than 40% of its characters are in math fonts (display equations fail this), its lines
    span on average at least half of the page's text width (table cells and figure labels fail this), it has >= 60
    characters, and it does not start with Figure/Fig./Table;
  - inline math kept: each run of math-font characters becomes one marked formula;
  - NFKC normalization (math alphanumerics -> letters) and repair of lost fi/fl ligatures ("de ned" -> "defined");
  - running headers/footers and license lines removed; sentences split on . ! ? and kept with 6-90 words.
Ellgen and Fleming render math as images in their PDFs, so their public LibreTexts pages are read instead (fetch_lt.py).
phaseB.py builds on these definitions and gives the values of Table 1; this script's own report is the earlier pass.
v2 (2026-12-05): the book stops at its back matter (first top-level PDF bookmark titled 'Data': data tables,
solutions, credits, index), as the LibreTexts sources skip their exercise and summary pages; LibreTexts \\ref{...}
becomes '#' instead of the digit '1', so reference numbers are not counted as numbers.

Source PDFs go in sources/ (not in this repository; see README.md)."""
import csv, json, os, random, re, statistics, sys, unicodedata
from collections import Counter, defaultdict
import pymupdf
sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'sources')
MATHFONT = re.compile(r'(?i)math|^mt2|cmmi|cmsy|cmex|msbm|msam|stixtwomath|symbol')
BOOKS = {   # name: (pdfs, body size band, math in text layer?[, top-level bookmark where the back matter starts])
    'Book v2.1.1': ([os.path.join(SRC, 'PhysicalChemistry_2.1.1_English.pdf')], (8.8, 10.3), True, 'Data'),
    'Book v1': ([os.path.join(SRC, 'PhysicalChemistry_version1_English.pdf')], (8.8, 10.3), True),
    'DeVoe': ([os.path.join(SRC, 'DeVoe_Thermodynamics_and_Chemistry_2e_v10.pdf')], (9.9, 11.0), True),
    'Snee': ([os.path.join(SRC, 'Snee_Free_Energy.pdf')], (11.9, 12.1), True),
    # Ellgen and Fleming: their PDFs render math as images, so their public LibreTexts pages (math as LaTeX) are used
    'Ellgen': ([os.path.join(HERE, 'cache', 'Ellgen.json')], None, True),
    'Fleming': ([os.path.join(HERE, 'cache', 'Fleming.json'), os.path.join(HERE, 'cache', 'Fleming_quantum.json')], None, True),
}


def lt_raw(caches):
    """(label, text) pairs from fetched LibreTexts pages; each section page gets a numeric label (a 'page')."""
    raw, k = [], 0
    for c in caches:
        for pg in json.load(open(c, encoding='utf-8'))['pages']:
            k += 1
            for para in pg.get('paras', []):
                para = re.sub(r'\\(?:eq)?ref\{[^}]*\}', '#', para)        # LaTeX references: not counted as numbers
                for part in para.split('\x04'):              # display math inside a paragraph = dropped block
                    raw.append((str(k), part.strip() or None) if part.strip() else (str(k), None))
                raw.append((str(k), None))                   # paragraph end
    return raw
M0, M1 = '\x01', '\x02'          # formula markers
WORD = re.compile(r"[A-Za-z]+(?:['’-][A-Za-z]+)*")
NUM = re.compile(r'(?<![A-Za-z\d.])\d+(?:[.,]\d+)*')
VOWELS = re.compile(r'[aeiouy]+')
SKIP = re.compile(r'(?i)license and was authored|shared under a cc|doi\.org|https?:|isbn')
LABELS = re.compile(r'^(?:(?:Why it matters|Key idea|Your turn|Worked example|Common misconception|Check yourself|'
                    r'Math skill|Math|Example \d+(?:\.\d+)*|Solution|Answer|Strategy|Note|Problem)[:.]?\s+|'
                    r'\(?[a-h]\)\s+|\[?[PECQ]\d+\.\d+\]?\s+|\d+\.\s+(?=[A-Z]))+')
EXCLUDE = re.compile(r'^(?:Before you start\b|Sections?\s+\d|Contents\b)|Before you start We use|^(?:Figure|Fig\.|Table)\s*[A-Z]?\d+(?:\.\d+)?:?')
REFENTRY = re.compile(r'^[A-Z][a-z]+, [A-Z]\.(?:, [A-Z]\.)*(?:,| &| and)|\(\d{4}\)\.\s*$|^\d+\.\s')


def syllables(w):
    w = w.lower().strip("'’-")
    if len(w) <= 3:
        return 1
    w = re.sub(r'(?:[^laeiouy]es|ed|[^laeiouy]e)$', '', w)
    w = re.sub(r'^y', '', w)
    return max(1, len(VOWELS.findall(w)))


def paragraphs(page):
    """Rebuild paragraphs from lines (some PDFs store every line as its own block): a new paragraph starts at a
    vertical gap larger than 0.8 line heights, a change of main font size, or a jump back to the left (new column)."""
    lines = [l for b in page.get_text('dict', flags=pymupdf.TEXT_PRESERVE_WHITESPACE)['blocks']
             for l in b.get('lines', []) if any(s['text'].strip() for s in l['spans'])]
    groups, cur = [], []
    def lsize(l):
        c = Counter()
        for s in l['spans']:
            c[round(s['size'], 1)] += len(s['text'].strip())
        return c.most_common(1)[0][0]
    for l in lines:
        if cur:
            p = cur[-1]
            h = p['bbox'][3] - p['bbox'][1]
            gap = l['bbox'][1] - p['bbox'][3]
            same_line = abs(l['bbox'][1] - p['bbox'][1]) < 0.5 * h     # spans split on one line
            if not same_line and (gap > 0.8 * h or gap < -2 * h or abs(lsize(l) - lsize(p)) > 0.6):
                groups.append(cur); cur = []
        cur.append(l)
    if cur:
        groups.append(cur)
    return [{'lines': g} for g in groups]


def page_blocks(page, band, text_w):
    out = []
    paras = paragraphs(page)
    # column width = median width of the page's long body-size lines (works for one- and two-column layouts)
    body_w = [l['bbox'][2] - l['bbox'][0] for p in paras for l in p['lines']
              if sum(len(s['text'].strip()) for s in l['spans']) > 40
              and any(band[0] <= round(s['size'], 1) <= band[1] for s in l['spans'])]
    text_w = statistics.median(body_w) if body_w else text_w
    for b in paras:
        lines = b.get('lines', [])
        if not lines:
            continue
        spans = [s for l in lines for s in l['spans'] if s['text'].strip()]
        if not spans:
            continue
        nchar = sum(len(s['text'].strip()) for s in spans)
        size = Counter()
        for s in spans:
            size[round(s['size'], 1)] += len(s['text'].strip())
        main = size.most_common(1)[0][0]
        mathc = sum(len(s['text'].strip()) for s in spans if MATHFONT.search(s['font']))
        boldc = sum(len(s['text'].strip()) for s in spans if re.search(r'(?i)bold|medi|semibold', s['font']))
        width = statistics.mean(l['bbox'][2] - l['bbox'][0] for l in lines)
        if not (band[0] <= main <= band[1]) or boldc > 0.5 * nchar or mathc > 0.4 * nchar or nchar < 60:
            out.append(None); continue                                  # dropped block (display math, figure text, ...)
        if width < 0.5 * text_w:
            out.append(None); continue
        # rebuild text with formula markers
        parts, inmath = [], False
        for l in lines:
            for s in l['spans']:
                t = s['text']
                m = bool(MATHFONT.search(s['font'])) and t.strip() != ''
                if m and not inmath:
                    parts.append(M0); inmath = True
                if not m and inmath and t.strip():
                    parts.append(M1); inmath = False
                parts.append(t)
            parts.append('\n')
        if inmath:
            parts.append(M1)
        txt = ''.join(parts)
        if re.match(r'\s*(Figure|Fig\.|Table)\s*\d', txt):
            out.append(None); continue
        out.append(txt)
    return out


def book_sentences(pdfs, band, stop=None):
    raw = []
    if pdfs[0].endswith('.json'):
        raw = lt_raw(pdfs)
        pdfs = []
    for p in pdfs:
        with pymupdf.open(p) as d:
            end = len(d)
            if stop:                                  # back matter starts at this top-level bookmark
                hits = [pno for lvl, title, pno in d.get_toc() if lvl == 1 and title.strip() == stop]
                assert len(hits) == 1, (p, stop, hits)
                end = hits[0] - 1                     # get_toc pages are 1-based
                print(f'{os.path.basename(p)}: back matter from PDF page {end + 1} (label {d[end].get_label()}) skipped')
            for i, pg in enumerate(d):
                if i >= end:
                    break
                xs = [b['bbox'] for b in pg.get_text('dict')['blocks'] if b.get('lines')]
                if not xs:
                    continue
                text_w = max(x[2] for x in xs) - min(x[0] for x in xs)
                for blk in page_blocks(pg, band, text_w):
                    raw.append((pg.get_label() or str(i + 1), blk))
    # running headers/footers: identical short lines on many pages
    norm = lambda l: re.sub(r'\d+', '#', l.strip().lower())
    freq = Counter(n for _, b in raw if b for n in {norm(l) for l in b.split('\n') if 0 < len(l.strip()) < 120})
    common = {n for n, c in freq.items() if c >= 30}
    # one running text stream of body blocks (sentences continue across blocks, pages and displayed equations);
    # front-matter pages (roman or non-numeric labels) are skipped
    stream = []
    for page, b in raw:
        if not re.fullmatch(r'\d+', page):
            continue
        if b is None:
            stream.append('\x04'); continue                             # a dropped block sits here
        t = '\n'.join(l for l in b.split('\n') if norm(l) not in common)
        stream.append(f'\x03{page}\x03' + t)
    t = unicodedata.normalize('NFKC', ' '.join(stream))
    t = re.sub(r'(\w)-\n(\w)', r'\1\2', t)
    t = re.sub(r'\s+', ' ', t).replace(M1 + ' ' + M0, ' ')            # merge adjacent formula runs
    # after a dropped block (e.g. a displayed equation that ended a sentence), a capital letter starts a new sentence
    t = re.sub(r'(?:\s*\x04)+\s*(?=(?:\x03\d+\x03)?[A-Z])', '. ', t)
    t = re.sub(r'\s*\x04\s*', ' ', t)
    sents, page = [], '?'
    for s in re.split(r'(?:(?<=[.!?])|(?<=[.!?][\]\)”"’]))\s+(?=(?:\x03\d+\x03)?[A-Z(“"\[' + M0 + '])', t):
        pm = re.findall(r'\x03(\d+)\x03', s)
        start_page = page if not s.lstrip().startswith('\x03') else pm[0]
        if pm:
            page = pm[-1]
        s = re.sub(r'\x03\d+\x03', '', s).strip()
        s = LABELS.sub('', s)
        if not s or s.rstrip(M1)[-1:] not in '.!?' or SKIP.search(s) or EXCLUDE.search(s):
            continue
        if s[0].islower() or REFENTRY.search(s):
            continue
        sents.append((start_page, s))
    return sents


def repair_ligatures(all_sents):
    vocab = Counter(w.lower() for sents in all_sents.values() for _, s in sents for w in WORD.findall(s))
    fixed = {}
    for name, sents in all_sents.items():
        out = []
        for page, s in sents:
            def join(m):
                a, b = m.group(1), m.group(2)
                for lig in ('fi', 'fl', 'ff', 'ffi'):
                    if vocab[(a + lig + b).lower()] >= 3:
                        return a + lig + b
                return m.group(0)
            s = re.sub(r'\b([A-Za-z]{1,10}) ([a-z]{1,10})\b', join, s)
            s = re.sub(r'\b(?:in|In) (nite\w*)', lambda m: m.group(0)[:2] + 'fi' + m.group(1), s)
            out.append((page, s))
        fixed[name] = out
    return fixed


CROSSREF = re.compile(r'^\s*(?:see\s+|cf\.\s+)?(?:Eqs?\.|Equations?|Sections?|Sec\.|Chapters?|Ch\.|Figs?\.|Figures?|Tables?|Examples?|Problems?|Boxes?|[PECQ]\d+\.\d+)', re.I)
STATE = re.compile(r'^\s*(?:s|l|g|aq|cr|am|sln|soln|ads)\s*$')


def paren_kinds(s):
    plain = re.sub(M0 + '.*?' + M1, ' ', s)                          # parentheses inside formulas are math
    k = Counter()
    k['math'] = len(re.findall(r'\(', ''.join(re.findall(M0 + '(.*?)' + M1, s))))
    for inner in re.findall(r'\(([^()]*)\)', plain):
        if CROSSREF.search(inner):
            k['crossref'] += 1
        elif STATE.search(inner) or re.search(r'\d|[/−^]|\b(?:mol|kJ|J|K|Pa|bar|nm|eV|cm|s)\b', inner):
            k['chem_units'] += 1
        elif not inner.strip():
            k['math'] += 1
        else:
            k['aside'] += 1
    return k


TRIVIAL = re.compile(r'^[\s−\-+×·°′″%0-9.,]*$')   # unit exponents, signs, bare digits: not a formula


def measure(page, s):
    formulas = sum(1 for run in re.findall(M0 + '(.*?)' + M1, s) if not TRIVIAL.match(run))
    plain = s.replace(M0, ' ').replace(M1, ' ')
    words = WORD.findall(re.sub(M0 + '.*?' + M1, ' ', s))
    nums = len(NUM.findall(re.sub(M0 + '.*?' + M1, ' ', s)))
    pk = paren_kinds(s)
    return dict(page=page, text=re.sub(r'\s+', ' ', plain).strip(), words=len(words),
                syl=sum(syllables(w) for w in words), formulas=formulas, numbers=nums, load=formulas + nums,
                parens=sum(pk.values()), aside=pk['aside'], crossref=pk['crossref'], chem_units=pk['chem_units'],
                pmath=pk['math'], semis=plain.count(';'), first=(WORD.findall(plain) or [''])[0].lower())


raw = {n: book_sentences(v[0], v[1]) for n, v in BOOKS.items()}
raw = repair_ligatures(raw)
data = {}
for n, sents in raw.items():
    rows = [measure(p, s) for p, s in sents]
    data[n] = [r for r in rows if 6 <= r['words'] <= 90]


def chunks(sents, size=1000):
    out, cur, k = [], [], 0
    for s in sents:
        cur.append(s); k += s['words']
        if k >= size:
            out.append(cur); cur, k = [], 0
    return out


def cm(c):
    lens = [s['words'] for s in c]; w = sum(lens); n = len(c)
    mean = lambda k: statistics.mean(s[k] for s in c)
    return dict(mean_len=statistics.mean(lens), long35=100 * sum(l > 35 for l in lens) / n,
                fk_grade=0.39 * w / n + 11.8 * sum(s['syl'] for s in c) / w - 15.59,
                cv_len=statistics.pstdev(lens) / statistics.mean(lens),
                formulas=mean('formulas'), numbers=mean('numbers'), load3=100 * sum(s['load'] >= 3 for s in c) / n,
                parens=mean('parens'), aside=mean('aside'), crossref=mean('crossref'),
                chem_units=mean('chem_units'), pmath=mean('pmath'), semis=mean('semis'))


ch = {n: [cm(c) for c in chunks(d)] for n, d in data.items()}


def cliffs(a, b):
    gt = sum(1 for x in a for y in b if x > y); lt = sum(1 for x in a for y in b if x < y)
    return (gt - lt) / (len(a) * len(b))


def ci(a, b, reps=1000):
    r = random.Random(1); v = sorted(cliffs([r.choice(a) for _ in a], [r.choice(b) for _ in b]) for _ in range(reps))
    return v[25], v[974]


ALL = ['Book v2.1.1', 'Book v1', 'DeVoe', 'Snee', 'Ellgen', 'Fleming']
MATHBOOKS = ['DeVoe', 'Snee', 'Ellgen', 'Fleming']   # all four now carry their math as text
KEYS = [('mean_len', 'Mean sentence length (words)', MATHBOOKS), ('long35', 'Sentences > 35 words (%)', MATHBOOKS),
        ('fk_grade', 'Flesch-Kincaid grade', MATHBOOKS), ('cv_len', 'Sentence-length variation (CV)', MATHBOOKS),
        ('formulas', 'Inline formulas per sentence', MATHBOOKS), ('numbers', 'Numbers in text per sentence', MATHBOOKS),
        ('load3', 'Sentences with >= 3 formulas+numbers (%)', MATHBOOKS),
        ('parens', 'Parentheses per sentence, all', MATHBOOKS), ('aside', '  of which prose asides', MATHBOOKS),
        ('crossref', '  of which cross-references', MATHBOOKS), ('chem_units', '  of which states/units/numbers', MATHBOOKS),
        ('pmath', '  of which inside formulas', MATHBOOKS), ('semis', 'Semicolons per sentence', ALL)]
L = []
P = L.append
P('READER-BURDEN MEASURES, PHASE A, version 2 (layout-aware extraction)')
P('Median [interquartile range] over 1,000-word chunks of body prose. Book, DeVoe, Snee: PDFs; Ellgen, Fleming:')
P('their public LibreTexts pages (their PDFs render math as images). Effect sizes: book vs the four pooled.\n')
P(f'{"":42}' + ''.join(f'{n:>21}' for n in ALL))
P(f'{"sentences / chunks":42}' + ''.join(f'{f"{len(data[n]):,} / {len(ch[n])}":>21}' for n in ALL))
for k, label, refs in KEYS:
    row = ''
    for n in ALL:
        v = sorted(x[k] for x in ch[n])
        row += f'{f"{statistics.median(v):.2f} [{v[len(v) // 4]:.2f}-{v[3 * len(v) // 4]:.2f}]":>21}'
    P(f'{label:42}' + row)
P("\nCliff's delta, book vs pooled references (+1: every book chunk higher; |d| < 0.15 negligible, < 0.33 small, < 0.47 medium, else large)")
for k, label, refs in KEYS:
    a = [x[k] for x in ch['Book v2.1.1']]; b = [x[k] for n in refs for x in ch[n]]
    d = cliffs(a, b); lo, hi = ci(a, b)
    P(f'  {label.strip():42} vs {"+".join(refs) if refs != ALL else "all four":16} d = {d:+.2f} ({lo:+.2f} to {hi:+.2f})')

P('\nRange check: is the book (v2.1.1) median outside the range of all four human books?')
for k, label, refs in KEYS:
    med = lambda n: statistics.median(x[k] for x in ch[n])
    b, hs = med('Book v2.1.1'), [med(n) for n in MATHBOOKS]
    where = 'below all four' if b < min(hs) else ('above all four' if b > max(hs) else 'within their range')
    P(f'  {label.strip():42} book {b:7.2f}   human {min(hs):.2f}-{max(hs):.2f}   {where}')
P("\nVersion 2.1.1 vs version 1 (Cliff's delta; + means higher in 2.1.1)")
for k, label, refs in KEYS:
    a = [x[k] for x in ch['Book v2.1.1']]; b = [x[k] for x in ch['Book v1']]
    d = cliffs(a, b); lo, hi = ci(a, b)
    P(f'  {label.strip():42} v1 {statistics.median(b):7.2f}  v2.1.1 {statistics.median(a):7.2f}   d = {d:+.2f} ({lo:+.2f} to {hi:+.2f})')

P('\nSentence openings: the 10 most common first words (share of sentences, %)')
for n in ALL:
    c = Counter(s['first'] for s in data[n]); top = c.most_common(10)
    P(f'  {n:12} {100 * sum(v for _, v in top) / len(data[n]):5.1f}%  ' + ', '.join(f'{w} {100 * v / len(data[n]):.1f}' for w, v in top))

UNITS = {'mol', 'kj', 'kpa', 'pa', 'bar', 'atm', 'nm', 'pm', 'cm', 'mm', 'ev', 'hz', 'kg', 'mg', 'ml'}
P("\nRecurring four-word frames (4-grams on >= 2% of a book's pages; per 10,000 words; top 12)")
for n in ALL:
    pages, total = defaultdict(set), 0
    for s in data[n]:
        ws = [w.lower() for w in WORD.findall(s['text'])]; total += len(ws)
        ws = [w if len(w) > 1 and w not in UNITS else '|' for w in ws]
        for i in range(len(ws) - 3):
            if '|' not in ws[i:i + 4]:
                pages[' '.join(ws[i:i + 4])].add(s['page'])
    npg = len({s['page'] for s in data[n]})
    fr = {g: len(p) for g, p in pages.items() if len(p) >= 0.02 * npg}
    P(f'  {n:12} {10000 * len(fr) / total:5.1f}  ' + '; '.join(f'"{g}" ({p})' for g, p in sorted(fr.items(), key=lambda x: -x[1])[:12]))

book = data['Book v2.1.1']
for f, label in [(lambda s: s['words'], 'LONGEST SENTENCES'), (lambda s: s['load'], 'MOST FORMULAS + NUMBERS'),
                 (lambda s: s['aside'] + s['semis'], 'MOST PROSE ASIDES + SEMICOLONS')]:
    P(f'\n5 {label} in the book (page label):')
    for s in sorted(book, key=f, reverse=True)[:5]:
        P(f'  p. {s["page"]} [{f(s)}]: {s["text"][:420]}')

open(os.path.join(HERE, 'phaseA2_results.txt'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
with open(os.path.join(HERE, 'phaseA2_chunks.csv'), 'w', encoding='utf-8', newline='') as fh:
    w = csv.writer(fh); keys = [k for k, _, _ in KEYS]; w.writerow(['book', 'chunk'] + keys)
    for n in ALL:
        for i, x in enumerate(ch[n]):
            w.writerow([n, i + 1] + [f'{x[k]:.4f}' for k in keys])
# random samples for the eye check
r = random.Random(7)
with open(os.path.join(HERE, 'phaseA2_samples.txt'), 'w', encoding='utf-8') as fh:
    for n in ALL:
        fh.write(f'== {n}\n')
        for s in r.sample(data[n], 12):
            fh.write(f'  p. {s["page"]} [w={s["words"]} f={s["formulas"]} n={s["numbers"]} aside={s["aside"]} xref={s["crossref"]} cu={s["chem_units"]} pm={s["pmath"]}] {s["text"][:300]}\n')
print('\n'.join(L))
