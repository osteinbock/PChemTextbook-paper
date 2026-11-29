"""fetch_lt.py -> body paragraphs (with inline math marked) of the Ellgen, Fleming and DeVoe LibreTexts books, from their
public section pages; cached locally in cache/<book>.json. About one request per second.

Roots: Ellgen and Fleming (thermodynamics/kinetics) by path; Fleming's quantum volume located from a page id that its
PDF links to. Section pages only (path segment like '12.05:'); exercise (.E), summary (.S), front and back matter skipped.
Paragraph text: <p> elements inside the content container. Inline math \\( \\) -> \\x01...\\x02 (one formula each);
display math \\[ \\] and $$ $$ -> \\x04 (a dropped block, as in the PDF pipeline)."""
import html as H, json, os, re, sys, time, urllib.parse, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
HOST = 'https://chem.libretexts.org'
UA = {'User-Agent': 'Mozilla/5.0 (research text statistics, low rate)'}
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cache')
os.makedirs(OUT, exist_ok=True)


def get(url, tries=3):
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                return r.read().decode('utf-8', 'replace')
        except Exception as e:
            if k == tries - 1:
                raise
            time.sleep(5 * (k + 1))


def tree(root_path):
    enc = urllib.parse.quote(urllib.parse.quote(root_path, safe=''), safe='')
    t = json.loads(get(f'{HOST}/@api/deki/pages/={enc}/tree?dream.out.format=json'))
    out = []
    def walk(n):
        if isinstance(n, dict):
            if 'page' in n:
                walk(n['page']); return
            p = n.get('path'); p = p.get('#text') if isinstance(p, dict) else p
            if p:
                out.append(p)
            if 'subpages' in n:
                walk(n['subpages'])
        elif isinstance(n, list):
            for x in n:
                walk(x)
    walk(t)
    return out


def root_of(page_id):
    info = json.loads(get(f'{HOST}/@api/deki/pages/{page_id}?dream.out.format=json'))
    p = info['path']; p = p.get('#text') if isinstance(p, dict) else p
    parts = p.split('/')
    return '/'.join(parts[:3])          # Bookshelves/<shelf>/<book>


def paragraphs(page_html):
    m = re.search(r'<section class="mt-content-container">(.*?)</section>', page_html, re.S)
    body = m.group(1) if m else ''
    paras = []
    for p in re.findall(r'<p\b[^>]*>(.*?)</p>', body, re.S):
        p = re.sub(r'\\\[(.*?)\\\]|\$\$(.*?)\$\$', ' \x04 ', p, flags=re.S)           # display math
        p = re.sub(r'\\\((.*?)\\\)', lambda mm: '\x01' + mm.group(1) + '\x02', p, flags=re.S)   # inline math
        p = re.sub(r'<[^>]+>', '', p)
        p = H.unescape(p)
        p = re.sub(r'\s+', ' ', p).strip()
        if p:
            paras.append(p)
    return paras


BOOKS = {
    'Ellgen': 'Bookshelves/Physical_and_Theoretical_Chemistry_Textbook_Maps/Thermodynamics_and_Chemical_Equilibrium_(Ellgen)',
    'Fleming': 'Bookshelves/Physical_and_Theoretical_Chemistry_Textbook_Maps/Physical_Chemistry_(Fleming)',
    'Fleming_quantum': None,  # from a page id in the quantum PDF
    'DeVoe': 'Bookshelves/Physical_and_Theoretical_Chemistry_Textbook_Maps/DeVoes_Thermodynamics_and_Chemistry',
}
BOOKS['Fleming_quantum'] = root_of('419487')
print('roots:', json.dumps(BOOKS, indent=1), flush=True)
for name, root in BOOKS.items():
    cache = os.path.join(OUT, name + '.json')
    if os.path.exists(cache):
        print(name, 'cached'); continue
    paths = [p for p in tree(root) if re.search(r'/\d+\.\d+[A-Za-z]?:', p.split('/')[-1] + ':') or re.search(r'/\d+(?:\.\d+)+:_', p)]
    paths = [p for p in paths if not re.search(r'/\d+\.(?:E|S)\d*:|Front_Matter|Back_Matter|Exercises|Summary', p)]
    print(name, 'section pages:', len(paths), flush=True)
    pages = []
    for k, p in enumerate(paths):
        url = HOST + '/' + urllib.parse.quote(p, safe='/()_')
        try:
            pages.append(dict(path=p, paras=paragraphs(get(url))))
        except Exception as e:
            pages.append(dict(path=p, error=str(e)))
        if k % 25 == 0:
            print(f'  {name} {k + 1}/{len(paths)}', flush=True)
        time.sleep(1.0)
    json.dump(dict(root=root, fetched=time.strftime('%Y-%m-%d %H:%M'), pages=pages), open(cache, 'w', encoding='utf-8'),
              ensure_ascii=False)
    n_ok = sum('paras' in x for x in pages)
    print(name, 'done:', n_ok, 'pages,', sum(len(x.get('paras', [])) for x in pages), 'paragraphs', flush=True)
