"""Privacy gate for the partner academy. Exit 1 on any hit, 2 on a configuration error.

Usage:
  python tools/scan_patterns.py src site docs README.md --denylist D1 [--denylist D2 ...]
  python tools/scan_patterns.py --staged    --require-denylist --denylist D1 ...   # what the next commit will contain
  python tools/scan_patterns.py --tree REV  --require-denylist --denylist D1 ...   # every file in a commit (pre-push)
  python tools/scan_patterns.py --text-file MSG --denylist D1 ...                  # commit message or release notes
  python tools/scan_patterns.py --text "..." --denylist D1 ...

Always checks: currency amounts, email addresses, contract/order/ticket-like numbers, tenant and
internal-site URLs, analyst-note citation markers, Japanese honorific + name patterns, and binary
files outside the approved asset list. Denylists (names, codes, hosts; one term per line) and the
reviewed-katakana list hold sensitive or review data: keep them OUTSIDE the repo, never commit them.

Denylist matching: whole word; case-insensitive for terms of 5+ characters. Katakana or hangul
terms match when not glued to other katakana (JA) or preceded by hangul (KO particles may follow).
--katakana-reviewed FILE: any katakana word in Japanese sources that is not in FILE is reported for
human review (catches transliterated names). Add words to FILE only after checking them.
"""
import os, re, sys, subprocess

PATTERNS = {
    'currency': re.compile(r'([£$€¥₩]\s?\d[\d,.]*(?![\d,.]*[\'"<])\s?[kKmM]?|\b\d[\d,.]*\s?(GBP|USD|EUR|JPY|KRW|INR|AUD)\b|\b(GBP|USD|EUR|JPY|KRW|INR|AUD)\s?\d)'),
    'email': re.compile(r'[\w.+-]+@[\w-]+\.[\w.]+'),
    'contract/order no.': re.compile(r'\bACT-\d+|\b[A-Z]{2}\d{2}[A-Z]{3}\d{3}\b|\bPO\s?#?\d{5,}|\b(?:CTO|STO)\s?0?\d{1,3}\b|\bC-[A-Z]{3,5}-\d{3,}\b|\bPLM-\d{4,}\b|\bOpp(?:ortunity)?\s?#\s?\d{5,}'),
    'tenant/internal url': re.compile(r'\b[\w-]+\.autodeskplm360\.net|\bplm360\b|\b[\w-]+\.sharepoint\.com|\bshare\.autodesk\.com|\b[\w-]+\.slack\.com|\b[\w-]+\.atlassian\.net', re.I),
    'source citation': re.compile(r'\[(?:F\d{4}|N\d{2})[\],\s]'),
    'ja honorific name': re.compile(r'(?<![仕同模多一異有態各文出枚両])[一-龥]{1,3}[ 　]?(?:さん|氏|殿)(?![一-龥]|式)|(?<![仕同模多一異有態各文出枚両])[一-龥]{2,3}様(?![式相々])'),
}
EMAIL_OK = re.compile(r'^(noreply@anthropic\.com|[\w.+-]*@users\.noreply\.github\.com)$', re.I)
JA_OK = re.compile(r'^(.*(仕様|同様|模様|多様|様式).*|本氏|彼氏)$')
BINARY_OK = re.compile(r'^(docs/assets/door-(ko|ja|en)\.png|src/assets/[\w.-]+\.(svg|png)|src/assets/icons/[a-z0-9-]+\.png|docs/\.nojekyll)$')
TEXT_EXT = ('.md', '.html', '.json', '.js', '.css', '.py', '.txt', '.ps1', '.svg', '.yml', '.yaml', '.gitignore')
KATA = re.compile(r'[ァ-ヶー・]{2,}')


def git(*a):
    return subprocess.run(['git', *a], capture_output=True, check=True).stdout


def is_ja(path):
    p = path.replace('\\', '/')
    return '/content/ja' in p or p.startswith('src/content/ja') or p.endswith('README.ja.md')


def load_terms(paths):
    terms = []
    for p in paths:
        terms += [t.strip() for t in open(p, encoding='utf-8').read().splitlines() if t.strip() and not t.startswith('#')]
    return sorted(set(terms), key=len, reverse=True)


def build_deny(terms):
    cjk = [t for t in terms if re.search(r'[ぁ-ヶ一-龥가-힣]', t)]
    lat = [t for t in terms if t not in cjk]
    rx = []
    cs = [t for t in lat if len(t) < 5]
    ci = [t for t in lat if len(t) >= 5]
    if cs: rx.append(re.compile(r'(?<![\w-])(' + '|'.join(map(re.escape, cs)) + r')(?![\w-])'))
    if ci: rx.append(re.compile(r'(?<![\w-])(' + '|'.join(map(re.escape, ci)) + r')(?![\w-])', re.I))
    ja = [t for t in cjk if not re.search(r'[가-힣]', t)]
    ko = [t for t in cjk if re.search(r'[가-힣]', t)]
    if ja: rx.append(re.compile(r'(?<![ァ-ヶー])(' + '|'.join(map(re.escape, ja)) + r')(?![ァ-ヶー])'))
    if ko: rx.append(re.compile(r'(?<![가-힣])(' + '|'.join(map(re.escape, ko)) + r')'))
    return rx


def main():
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass
    args = sys.argv[1:]
    opt = {'deny': [], 'staged': False, 'tree': None, 'texts': [], 'kata': None, 'require': False}
    paths = []
    i = 0
    while i < len(args):
        a = args[i]
        if a == '--denylist': opt['deny'].append(args[i + 1]); i += 2
        elif a == '--staged': opt['staged'] = True; i += 1
        elif a == '--tree': opt['tree'] = args[i + 1]; i += 2
        elif a == '--text': opt['texts'].append(('<text>', args[i + 1])); i += 2
        elif a == '--text-file': opt['texts'].append((args[i + 1], open(args[i + 1], encoding='utf-8', errors='replace').read())); i += 2
        elif a == '--katakana-reviewed': opt['kata'] = args[i + 1]; i += 2
        elif a == '--require-denylist': opt['require'] = True; i += 1
        else: paths.append(a); i += 1

    missing = [p for p in opt['deny'] if not os.path.isfile(p)]
    if missing or (opt['require'] and not opt['deny']):
        print('GATE CONFIG ERROR: denylist missing:', missing or '(none given)')
        sys.exit(2)
    terms = load_terms(opt['deny'])
    if opt['require'] and len(terms) < 100:
        print('GATE CONFIG ERROR: denylist has only %d terms' % len(terms))
        sys.exit(2)
    rx_deny = build_deny(terms)
    kata_ok = None
    if opt['kata']:
        if not os.path.isfile(opt['kata']):
            print('GATE CONFIG ERROR: reviewed-katakana list missing:', opt['kata'])
            sys.exit(2)
        kata_ok = set(t.strip() for t in open(opt['kata'], encoding='utf-8').read().splitlines() if t.strip())

    # Collect (name, text) pairs and binary file names
    items, binaries = list(opt['texts']), []
    if opt['staged'] or opt['tree']:
        if opt['staged']:
            names = git('diff', '--cached', '--name-only', '--diff-filter=ACMR', '-z').decode('utf-8').split('\0')
            spec = lambda n: ':' + n
        else:
            names = git('ls-tree', '-r', '--name-only', '-z', opt['tree']).decode('utf-8').split('\0')
            spec = lambda n: opt['tree'] + ':' + n
        for n in filter(None, names):
            items.append(('<path>', n))
            if n.lower().endswith(TEXT_EXT) or '.' not in os.path.basename(n):
                items.append((n, git('show', spec(n)).decode('utf-8', errors='replace')))
            else:
                binaries.append(n)
    for a in paths:
        walk = os.walk(a) if os.path.isdir(a) else [(os.path.dirname(a), None, [os.path.basename(a)])]
        for dp, _, fns in walk:
            for f in fns:
                p = os.path.join(dp, f)
                if f.lower().endswith(TEXT_EXT):
                    items.append((p, open(p, encoding='utf-8', errors='replace').read()))

    total = 0
    new_kata = {}
    for name, text in items:
        if name == '<path>':
            if re.search(r'(^|/)(_work|corpus|notes)/|denylist|katakana_reviewed', text, re.I):
                print(f'{text} [forbidden path]'); total += 1
            continue
        for n, line in enumerate(text.splitlines(), 1):
            hits = []
            for k, rx in PATTERNS.items():
                for m in rx.finditer(line):
                    v = m.group(0)
                    if k == 'email' and EMAIL_OK.match(v): continue
                    if k == 'ja honorific name' and JA_OK.match(v): continue
                    hits.append((k, v))
            for rx in rx_deny:
                hits += [('denylist', m.group(1)) for m in rx.finditer(line)]
            if kata_ok is not None and is_ja(name):
                for m in KATA.finditer(line):
                    w = m.group(0).strip('・')
                    if len(w) >= 2 and w not in kata_ok:
                        new_kata.setdefault(w, f'{name}:{n}')
            for k, v in hits:
                total += 1
                print(f'{name}:{n} [{k}] {v}')
    for n in binaries:
        if not BINARY_OK.match(n):
            total += 1
            print(f'{n} [binary not on approved list: review it, then add to BINARY_OK]')
    for w, where in sorted(new_kata.items()):
        total += 1
        print(f'{where} [katakana word not reviewed: check it is not a name] {w}')
    print('TOTAL HITS', total)
    sys.exit(1 if total else 0)


if __name__ == '__main__':
    main()
