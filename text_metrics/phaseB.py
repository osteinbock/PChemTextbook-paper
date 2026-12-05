"""phaseB.py -> math load per sentence with formulas sorted into kinds, the same rules for every book.

Sentences come from phaseA2's extraction (book and Snee from their PDFs; DeVoe, Ellgen and Fleming from their public
LibreTexts pages, where the math is LaTeX). DeVoe's PDF is also run, for comparison only: its math fonts split
formulas at every text-font subscript and map '/' to '=', so its formulas cannot be classified.

1. Merge: two math runs separated only by operators, digits, brackets, or one short token without spaces (a
   text-font subscript such as 'm' or 'JT', or 'ln') are one formula. Commas, periods and words separate formulas.
2. Classify each formula (unit exponents and bare signed digits are not formulas, as in Table 1):
   equation    contains a relation sign (= < > ≈ ≤ ≥ ∝ → ⇌ ≡ ∼ ≠ ...)
   quantity    starts with a digit (a number with its unit set in math): counted as a number
   expression  contains an operator (+ − × · / parentheses, root, sum, integral, ln, exp, fraction)
   term        anything else: one symbol or a product of symbols (T, ΔG, C_p,m, RT, pV)
   Integer exponents (mol^-1, T^-1) are not operators.
3. Per sentence: terms; expressions; equations; numbers = numbers in the text + quantities.
   Heavy sentence: expressions + equations + numbers >= 3.
v2 (2026-12-05), three fixes after an audit:
 - the book is measured without its back matter (data tables, solutions, credits, index; see phaseA2.py);
 - cross-reference numbers (Eq. 2.3, Figures 1.5 and 1.6, Section 4.6, Table 2, Chapter 12) are not numbers;
 - a text-font subscript between two math runs may be followed by a space ('K sp = 1.8 × 10−10' is one formula;
   PyMuPDF writes a space after such a subscript, which split the book's formulas)."""
import json, os, random, re, statistics, sys
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'phaseA2.py'), encoding='utf-8').read().split('raw = {n: book_sentences')[0]
ns = {'__file__': os.path.join(HERE, 'phaseA2.py')}
exec(compile(src, 'phaseA2-defs', 'exec'), ns)
M0, M1, TRIVIAL, NUM, WORD = ns['M0'], ns['M1'], ns['TRIVIAL'], ns['NUM'], ns['WORD']
B = ns['BOOKS']
_dv = json.load(open(os.path.join(HERE, 'cache', 'DeVoe.json'), encoding='utf-8'))      # body sections only
_dv['pages'] = [p for p in _dv['pages'] if not re.search(r'Problem|Exercise|Summary|Appendix', p['path'].split('/')[-1])]
DISPLAY = re.compile(r'\\begin\{((?:equation|gather|align|alignat|multline|tabular)\*?)\}.*?\\end\{\1\}', re.S)
for p in _dv['pages']:      # DeVoe's pages keep displayed equations inside <p> as \begin{equation}: a dropped block
    p['paras'] = [DISPLAY.sub(' \x04 ', x) for x in p.get('paras', [])]
json.dump(_dv, open(os.path.join(HERE, 'cache', 'DeVoe_body.json'), 'w', encoding='utf-8'), ensure_ascii=False)
BOOKS = {'Book': B['Book v2.1.1'], 'DeVoe PDF': B['DeVoe'],
         'DeVoe': ([os.path.join(HERE, 'cache', 'DeVoe_body.json')], None, True),
         'Snee': B['Snee'], 'Ellgen': B['Ellgen'], 'Fleming': B['Fleming']}
LATEX = {'DeVoe', 'Ellgen', 'Fleming'}
REFS = ['DeVoe', 'Snee', 'Ellgen', 'Fleming']

UNIT = (r'(?:(?:[kmµμnpcMGd]?(?:J|K|mol|g|m|s|Pa|bar|L|V|eV|Hz|W|C|A|atm|Torr|mmHg|cal|N|D|M|h|min|ppm|Å|amu|Da))'
        r'|°C|°|%)')
TOK = r'(?:[=<>≈≤≥+\-−×·/()\[\]0-9.^′∂Δ]+|' + UNIT + r'(?:[−\-]?\d+)?|ln|log|exp)'
# gap between two math runs that still belongs to one formula: operators, digits, units, ln; or one short token
GAP = re.compile(r'\s*(?:' + TOK + r'\s*)*|[A-Za-z()]{1,3}\s*')
# cross-references: a reference word followed by one or more reference numbers (Eqs. 2.3 and 2.4; Figure 1.5A)
_REFNO = r'\(?(?:#|[A-Z]?\d+(?:[.\-–]\d+)*[A-Za-z]?)\)?'
XREF = re.compile(r'(?i)(?:\b(?:Eqs?\.|Equations?|Sections?|Secs?\.|Chapters?|Ch\.|Figs?\.|Figures?|Tables?|Examples?|'
                  r'Problems?|Exercises?|Box(?:es)?|Appendix)|§)\s*' + _REFNO +
                  r'(?:\s*(?:,|and|or|to|–|-|&)\s*' + _REFNO + r')*')


def merge(s):
    while True:
        t = re.sub(M1 + '([^' + M0 + M1 + ']*?)' + M0, lambda m: m.group(1) if GAP.fullmatch(m.group(1)) else m.group(0), s)
        if t == s:
            return s
        s = t


REL = re.compile(r'[=<>≈≤≥∝→⇌⇄≡∼≠↔⟶≪≫⇒]')
OP = re.compile(r'[+−\-×·/()√∑∫∏∙±÷]|\b(?:ln|log|exp|sin|cos)\b')
EXP = re.compile(r'(?<=[A-Za-zΑ-ωµμ°)\]])[−\-]?\d+')                 # superscripts and subscripts: mol−1, T2, k−1
CHARGE = re.compile(r'(?<=[A-Za-z\d)\]])\d*[+−\-](?=\s|$|[,;)\]])')     # ion charges: K+, SO42−, Xq−
SCI = re.compile(r'[×·]\s*10[−\-]?\d*')                                 # 6.626 × 10−34
QTY = re.compile(r'[−\-]?\d[\d.,\s]*(?:' + SCI.pattern + r')?\s*(?:' + UNIT + r'(?:[−\-]?\d+)?\s*)*')
LTX = [(r'\\(?:times)', '×'), (r'\\(?:cdot|bullet)', '·'), (r'\\circ', '°'), (r'\\(?:approx|simeq|cong)', '≈'),
       (r'\\(?:leq|le)', '≤'), (r'\\(?:geq|ge)', '≥'), (r'\\(?:longrightarrow|rightarrow|to)', '→'),
       (r'\\rightleftharpoons', '⇌'), (r'\\propto', '∝'), (r'\\equiv', '≡'), (r'\\sim', '∼'), (r'\\(?:neq|ne)', '≠'),
       (r'\\ll', '≪'), (r'\\gg', '≫'), (r'\\lt', '<'), (r'\\gt', '>'), (r'\\leftrightarrow', '↔'), (r'\\Rightarrow', '⇒'),
       (r'\\(?:frac|dfrac|tfrac)', '/'), (r'\\sqrt', '√'), (r'\\sum', '∑'), (r'\\int', '∫'), (r'\\prod', '∏'),
       (r'\\pm|\\mp', '±'), (r'\\div', '÷'), (r'\\(?:ln|log|exp|sin|cos)', lambda m: ' ' + m.group(0)[1:] + ' '),
       (r'\\[,;:! ]|~|\\quad|\\qquad', ' '), (r'\\left|\\right', ''),
       (r'\\(?:text|mathrm|mathit|mathbf|mathsf|boldsymbol|textrm|textit|rm|it|bf|mbox|operatorname|ce|units?)', ''),
       (r'\\K', ' K'), (r'\\mol', ' mol'), (r'\\br', ' bar'), (r'\\kJmol', ' kJ mol−1'), (r'\\Jmol', ' J mol−1'),
       (r'\\[A-Za-z]+\*?', 'x'), (r'[{}^_$]', '')]                   # any other command: a symbol (Greek, DeVoe macros)


def to_glyph(latex):
    """LaTeX -> plain characters, enough to see relation signs, operators and numbers (letters do not matter)."""
    s = latex
    for a, b in LTX:
        s = re.sub(a + r'(?![A-Za-z])' if a.endswith(')') or a[-1].isalpha() else a, b, s)
    return s


def classify(run, latex):
    r = to_glyph(run) if latex else run
    r = re.sub(r'\s+', ' ', r).strip()
    if not r or re.fullmatch(r'[°′∗*\s]+', r):
        return None
    if TRIVIAL.match(r):                                         # digits and signs only
        if re.search(r'\d', r) and not re.fullmatch(r'[−\-+]?\s*\d', r):
            return 'quantity'                                    # a number set in math: 1695, 1.0 × 10−3
        return None                                              # a unit exponent (−1, 2) or a sign
    if REL.search(r):
        return 'equation'
    if QTY.fullmatch(r):
        return 'quantity'                                        # a number with its unit: counted as a number
    return 'expression' if OP.search(EXP.sub('', CHARGE.sub('', SCI.sub('', r)))) else 'term'


def measure(page, s, latex):
    base = ns['measure'](page, s)                    # Table 1 as it stands: words, syllables, unmerged formulas ...
    s = merge(s)
    plain = re.sub(M0 + '.*?' + M1, ' ', s)
    xrefs = XREF.findall(plain)
    text_nums = len(NUM.findall(XREF.sub(' ', plain)))
    runs = re.findall(M0 + '(.*?)' + M1, s)
    kinds = [classify(x, latex) for x in runs]
    c = Counter(k for k in kinds if k)
    base.update(terms=c['term'], exprs=c['expression'], eqs=c['equation'], qty=c['quantity'],
                nums=text_nums + c['quantity'], formulas_merged=sum(c.values()) - c['quantity'],
                runs=[(x, k) for x, k in zip(runs, kinds) if k], xrefs=xrefs)
    base['heavy'] = base['exprs'] + base['eqs'] + base['nums']
    base['load_merged'] = base['formulas_merged'] + base['nums']
    return base


raw = {n: ns['book_sentences'](v[0], v[1], *v[3:4]) for n, v in BOOKS.items()}
raw = ns['repair_ligatures'](raw)
data = {n: [r for r in (measure(p, s, n in LATEX) for p, s in sents) if 6 <= r['words'] <= 90] for n, sents in raw.items()}


def chunks(sents, size=1000):                       # as in phaseA2
    out, cur, k = [], [], 0
    for s in sents:
        cur.append(s); k += s['words']
        if k >= size:
            out.append(cur); cur, k = [], 0
    return out


def cliffs(a, b):
    gt = sum(1 for x in a for y in b if x > y); lt = sum(1 for x in a for y in b if x < y)
    return (gt - lt) / (len(a) * len(b))


def ci(a, b, reps=1000):
    r = random.Random(1); v = sorted(cliffs([r.choice(a) for _ in a], [r.choice(b) for _ in b]) for _ in range(reps))
    return v[25], v[974]


ns.update(chunks=chunks, cliffs=cliffs, ci=ci)


def cm(c):
    n = len(c); lens = [s['words'] for s in c]; w = sum(lens)
    mean = lambda k: statistics.mean(s[k] for s in c)
    return dict(mean_len=mean('words'), long35=100 * sum(l > 35 for l in lens) / n,
                fk=0.39 * w / n + 11.8 * sum(s['syl'] for s in c) / w - 15.59, cv=statistics.pstdev(lens) / mean('words'),
                f_old=mean('formulas'), load3_old=100 * sum(s['load'] >= 3 for s in c) / n,
                f_merged=mean('formulas_merged'), terms=mean('terms'), exprs=mean('exprs'), eqs=mean('eqs'),
                ee=statistics.mean(s['exprs'] + s['eqs'] for s in c), nums=mean('nums'),
                load3_merged=100 * sum(s['load_merged'] >= 3 for s in c) / n,
                heavy3=100 * sum(s['heavy'] >= 3 for s in c) / n, parens=mean('parens'), semis=mean('semis'))


ch = {n: [cm(c) for c in ns['chunks'](d)] for n, d in data.items()}
KEYS = [('mean_len', 'Words per sentence'), ('long35', 'Sentences >35 words, %'), ('fk', 'Flesch-Kincaid grade'),
        ('cv', 'Sentence-length CV'), ('f_old', 'Formulas/sent., unmerged (Table 1)'),
        ('load3_old', '>=3 formulas+numbers, % (Table 1)'), ('f_merged', 'Formulas/sent., merged'),
        ('terms', '  terms per sentence'), ('exprs', '  expressions per sentence'), ('eqs', '  equations per sentence'),
        ('ee', 'Expressions+equations per sentence'), ('nums', 'Numbers per sentence (text+quantities)'),
        ('load3_merged', '>=3 formulas+numbers, %, merged'), ('heavy3', '>=3 expr./eq./numbers, %'),
        ('parens', 'Parentheses per sentence'), ('semis', 'Semicolons per sentence')]
med = lambda n, k: statistics.median(x[k] for x in ch[n])
L = []; P = L.append
names = list(BOOKS)
P('Medians over 1,000-word chunks. Range check and d: book vs ' + ', '.join(REFS) + ' (DeVoe from LibreTexts).\n')
P(f'{"":42}' + ''.join(f'{n:>11}' for n in names) + f'{"range":>9}{"d":>7}')
P(f'{"sentences / chunks":42}' + ''.join(f'{f"{len(data[n])}/{len(ch[n])}":>11}' for n in names))
P(f'{"cross-references removed per sentence":42}' + ''.join(f'{sum(len(s["xrefs"]) for s in data[n]) / len(data[n]):11.3f}' for n in names))
for k, label in KEYS:
    b, hs = med('Book', k), [med(n, k) for n in REFS]
    where = 'below' if b < min(hs) else ('above' if b > max(hs) else 'in')
    a = [x[k] for x in ch['Book']]; r = [x[k] for n in REFS for x in ch[n]]
    d = ns['cliffs'](a, r); lo, hi = ns['ci'](a, r)
    sig = '*' if lo > 0 or hi < 0 else ' '
    P(f'{label:42}' + ''.join(f'{med(n, k):11.2f}' for n in names) + f'{where:>9}{d:+7.2f}{sig}')
P('\n* 95% bootstrap CI of d excludes zero.')
TAB = {}
for k, label in KEYS:
    a = [x[k] for x in ch['Book']]; r = [x[k] for n in REFS for x in ch[n]]
    d = cliffs(a, r); lo, hi = ci(a, r)
    TAB[k] = dict(med={n: med(n, k) for n in names}, d=d, sig=lo > 0 or hi < 0,
                  outside=med('Book', k) < min(med(n, k) for n in REFS) or med('Book', k) > max(med(n, k) for n in REFS))
json.dump(dict(chunks={n: len(ch[n]) for n in names}, sentences={n: len(data[n]) for n in names}, rows=TAB),
          open(os.path.join(HERE, 'phaseB_table.json'), 'w', encoding='utf-8'), indent=1)
out = '\n'.join(L)
print(out)
open(os.path.join(HERE, 'phaseB_results.txt'), 'w', encoding='utf-8').write(out + '\n')

# samples for checking: 10 random formulas of each kind per book, and 4 heavy sentences per book
rnd = random.Random(3)
with open(os.path.join(HERE, 'phaseB_samples.txt'), 'w', encoding='utf-8') as fh:
    for n in names:
        allruns = [(x, k) for s in data[n] for x, k in s['runs']]
        fh.write(f'=== {n}: {Counter(k for _, k in allruns)}\n')
        for kind in ('term', 'expression', 'equation', 'quantity'):
            xs = [x for x, k in allruns if k == kind]
            fh.write(f'  {kind}: ' + '  |  '.join(x.strip()[:60] for x in rnd.sample(xs, min(10, len(xs)))) + '\n')
        xr = [x for s in data[n] for x in s['xrefs']]
        fh.write(f'  cross-references ({len(xr)}): ' + '  |  '.join(rnd.sample(xr, min(25, len(xr)))) + '\n')
        heavy = [s for s in data[n] if s['heavy'] >= 3]
        for s in rnd.sample(heavy, min(4, len(heavy))):
            fh.write(f'  HEAVY e={s["exprs"]} q={s["eqs"]} n={s["nums"]}: {s["text"][:260]}\n')
        fh.write('\n')
print('samples -> phaseB_samples.txt')
