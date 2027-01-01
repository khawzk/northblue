#!/usr/bin/env python3
"""Daily site update, run by .github/workflows/daily.yml (no AI involved).
  python3 scripts/daily/update.py            fetch public data, then rebuild pages
  python3 scripts/daily/update.py --offline  rebuild pages from data/ only
Sources: METAHUB ladder JSON (VS META grids, play rate), onepiecetopdecks deck table (Asian top lists).
Major events those two miss are added by hand as data/events/<date>-<name>.json (format: data/README.md).
Exit code 2 = pages are fine but a source could not be read; the workflow still publishes, then reports it."""
import datetime as dt, glob, json, os, re, sys, time, urllib.request
from html.parser import HTMLParser
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import decks
from decks import ROOT, key, pnorm

DATA = os.path.join(ROOT, 'data')
CARD = re.compile(r'^(?:(?:OP|EB|ST|PRB)\d\d|P)-\d{3}$')
COUNTRY = {'JAPAN': 'JP', 'JP': 'JP', 'MALAYSIA': 'MY', 'MY': 'MY', 'SINGAPORE': 'SG', 'SG': 'SG', 'HONG KONG': 'HK', 'HK': 'HK', 'THAILAND': 'TH', 'TH': 'TH',
           'PHILIPPINES': 'PH', 'PH': 'PH', 'TAIWAN': 'TW', 'TW': 'TW', 'INDONESIA': 'ID', 'ID': 'ID', 'KOREA': 'KR', 'KR': 'KR', 'VIETNAM': 'VN', 'VN': 'VN'}
PAGE_CTY = {'MY': 'Malaysia'}     # lists.json spells this one out
problems = []


def load(n):
    with open(os.path.join(DATA, n), encoding='utf-8') as f: return json.load(f)


def save(n, rows):                # one record per line keeps the daily diffs small
    with open(os.path.join(DATA, n), 'w', encoding='utf-8') as f:
        f.write('[\n' + ',\n'.join(json.dumps(x, ensure_ascii=False, separators=(',', ':')) for x in rows) + '\n]\n')


def get(url):
    for i in range(3):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'northblue-site-update/1.0'})
            with urllib.request.urlopen(req, timeout=60) as r: return r.read().decode('utf-8', 'replace')
        except Exception as e:
            err = e; time.sleep(10 * (i + 1))
    raise RuntimeError(f'{url}: {err}')


def clean(s, n=60): return re.sub(r'\s+', ' ', re.sub(r'[\x00-\x1f<>]', ' ', str(s or ''))).strip()[:n]
def days(a, b): return abs((dt.date.fromisoformat(a) - dt.date.fromisoformat(b)).days)


def place(s):
    s = str(s or '').strip()
    for p, pat in ((1, r'Champion|1(st)?\b|優勝|冠军'), (2, r'2(nd)?\b|Top ?2\b|準優勝|亚军'), (4, r'[34](rd|th)?\b|(Top ?|T)4\b'),
                   (8, r'[5-8](th)?\b|(Top ?|T)8\b'), (16, r'(9|1[0-6])(th)?\b|(Top ?|T)16\b')):
        if re.match(pat, s, re.I): return p


def tier(ev):
    if '3v3' in ev: return '3v3'
    if re.search(r'Coliseum', ev): return 'col'
    if re.search(r'エリア大会|Regional|區域決賽|Championship|1v1 CS|1on1|地区|^CS\b', ev, re.I): return 'reg'


def parse_deck(s):
    out = {}
    for part in s.split(','):
        m = re.match(r'^([A-Z]+\d*-\d{3})\*(\d+)$', part.strip())
        if not m or not CARD.match(m[1]): return None
        out[m[1]] = out.get(m[1], 0) + int(m[2])
    return [[c, n] for c, n in out.items()] if sum(out.values()) == 51 else None


# ---------- sources
def auto_leader(lid, name, colors):
    """A leader nobody has named yet gets 'colour initials + short name' (Red/Black Sabo -> RK Sabo)."""
    L = load('leaders.json')
    if key(lid) or lid in L or not CARD.match(lid): return
    m = re.search(r'\((.+?)\)', name); short = m[1] if m else re.sub(r'.*[. ](?=\w+$)', '', name)
    short = re.sub(r"[^A-Za-z' -]", '', short).strip()
    if not short: return
    L[lid] = ''.join({'Black': 'K'}.get(c, c[:1]) for c in colors) + ' ' + short
    if L[lid] in [v[0] for v in decks.DN.values()]: L[lid] += ' ' + lid.split('-')[0]
    with open(os.path.join(DATA, 'leaders.json'), 'w', encoding='utf-8') as f: json.dump(L, f, ensure_ascii=False, indent=1); f.write('\n')
    decks.LJ[lid] = L[lid]; key(lid); print('new leader', lid, L[lid])


def metahub(cfg):
    import vsmeta
    base = f"https://optcgwebsim.com/api/hub/{cfg['metahub']}/"
    o = json.loads(get(base + 'overview.json')); old = load('metahub.json')
    iso = lambda s: dt.date.fromisoformat(s[:10]).isoformat()
    if iso(o['updated']) <= old['updated']: return print('metahub: still', old['updated'])
    if iso(o['from']) < cfg['format_start']: return print('metahub: window starts before the ban list, kept', old['updated'])
    allb = o['brackets']['all']; top = sorted(allb['leaders'], key=lambda x: -x['n'])[:20]
    for x in top: auto_leader(x['ld'], x['name'], x['colors'])
    ids, L = {x['ld'] for x in top}, {}
    for ld in dict.fromkeys(p[1] for p in vsmeta.PAGES):
        x = json.loads(get(base + f'all/leader/{ld}.json')); time.sleep(1)
        L[ld] = {k: int(x[k]) for k in ('n', 'w', 'fw', 'fl', 'sw', 'sl')}
        L[ld]['hh'] = {k: [int(v) for v in h] for k, h in x['hh'].items() if k in ids and h[0]}
    new = dict(updated=iso(o['updated']), games=int(allb['games']), top=[[x['ld'], clean(x['name']), '', int(x['n'])] for x in top], leaders=L)
    new['from'] = iso(o['from'])
    with open(os.path.join(DATA, 'metahub.json'), 'w', encoding='utf-8') as f: json.dump(new, f, ensure_ascii=False, separators=(',', ':'))
    print('metahub:', new['from'], '->', new['updated'], new['games'], 'games')


class Table(HTMLParser):
    def __init__(s): super().__init__(); s.rows = []; s.cell = None
    def handle_starttag(s, t, a):
        if t == 'tr': s.rows.append([])
        elif t in ('td', 'th') and s.rows: s.cell = []
    def handle_endtag(s, t):
        if t in ('td', 'th') and s.cell is not None: s.rows[-1].append(''.join(s.cell).strip()); s.cell = None
    def handle_data(s, d):
        if s.cell is not None: s.cell.append(d)


def topdecks(cfg):
    """Rows: deck string | colour | slug | name | M/D/YYYY | country | player | place | event type | host"""
    t = Table(); t.feed(get(cfg['topdecks_url'])); out = []; valid = 0
    for c in t.rows:
        m = re.search(r'(\d+)/(\d+)/(\d{4})', c[5]) if len(c) >= 11 else None
        if not m: continue
        valid += 1
        date = f'{m[3]}-{int(m[1]):02d}-{int(m[2]):02d}'; cty = COUNTRY.get(c[6].upper())
        if date < cfg['topdecks_from'] or not cty: continue
        deck = ','.join(f'{x[1]}*{x[0]}' for x in re.findall(r'(\d+)n([A-Z]+\d*-\d{3})', c[0]))
        out.append(dict(src='optd', date=date, cty=cty, player=clean(c[7]), place=clean(c[8], 30), tn=clean(c[9], 40), host=clean(c[10]), leader=deck.split('*')[0], deck=deck))
    if not valid: raise RuntimeError('topdecks: table has no readable rows, its layout may have changed')
    print('topdecks:', valid, 'rows,', len(out), 'since', cfg['topdecks_from']); return out


def events():
    """data/events/*.json: [{date, cty, name, short?, host?, top:[{place, player, leader, deck}]}]"""
    out = []
    for f in sorted(glob.glob(os.path.join(DATA, 'events', '*.json'))):
        for e in json.load(open(f, encoding='utf-8')):
            for t in e['top']:
                out.append(dict(src='egman', date=e['date'], cty=e['cty'], player=clean(t['player']), place=t['place'], event=e['name'], tn=clean(e.get('short') or e['name']),
                                host=clean(e.get('host') or 'Bandai'), leader=t['leader'], deck=t.get('deck', '')))
    return out


# ---------- stores
def merge(entries):
    lists, results = load('lists.json'), load('results.json'); nl = nr = 0
    for e in entries:
        k = key(e['leader'])
        if not k: print('skipped, unnamed leader', e['leader'], e['player']); continue
        p = place(e['place']); ev = e.get('event') or f"{e['tn']}（{e['host']}）"; t = tier(ev)
        if t and p:
            dup = [r for r in results if r['deck'] == k and r['tier'] == t and days(r['date'], e['date']) <= 2 and r['country'] in (e['cty'], '')
                   and (pnorm(r['player']) == pnorm(e['player']) or r['event'] == ev and r['place'] == p and r['src'] == 'seed')]
            if not dup: results.append(dict(date=e['date'], tier=t, event=ev, country=e['cty'], place=p, deck=k, player=e['player'], src='optd' if e['src'] == 'optd' else 'official')); nr += 1
        cards = parse_deck(e['deck']) if e['deck'] else None
        if not cards or not p: continue
        same = lambda x: sorted(map(tuple, x['cards'])) == sorted(map(tuple, cards))
        old = [x for x in lists if x['d'] == k and ((pnorm(x['au']) == pnorm(e['player']) and (days(x['iso'], e['date']) <= 2 or same(x)))
                                                    or (x.get('src') != e['src'] and days(x['iso'], e['date']) <= 2 and same(x)))]
        pl = ({1: '1st', 2: '2nd', 4: 'T4', 8: 'T8', 16: 'T16'}[p] if e['src'] == 'egman' else e['place'])
        rec = dict(d=k, date=f"{int(e['date'][5:7])}/{e['date'][8:]}", cty=PAGE_CTY.get(e['cty'], e['cty']), au=e['player'], pl=pl, tn=e['tn'], host=e['host'], cards=cards, src=e['src'], iso=e['date'])
        if not old: lists.append(rec); nl += 1
        elif e['src'] == 'egman' and old[0].get('src') == 'optd': old[0].update(rec)     # official record replaces the repost
    print(f'new: {nl} lists, {nr} major results')
    if nl or nr: save('lists.json', lists); save('results.json', results)


def build():
    import index, home, vsmeta
    D = {n: load(n + '.json') for n in ('config', 'lists', 'results', 'reports', 'metahub')}
    IX = index.build(D)
    with open(os.path.join(ROOT, 'scripts', 'daily', 'page_lists.py'), encoding='utf-8') as f: code = f.read()
    exec(compile(code, 'page_lists.py', 'exec'), {'IX': IX, 'A': D['lists'], '__file__': os.path.join(ROOT, 'scripts', 'daily', 'page_lists.py'), '__name__': 'page_lists'})
    home.sync(IX, D['lists']); vsmeta.apply(D['metahub'])
    print('index:', ', '.join(f"{decks.DN[r['deck']][0]} {r['idx']}" for r in IX['rows'][:8]), '| data to', IX['last'])


if __name__ == '__main__':
    cfg = load('config.json'); entries = []
    if '--offline' not in sys.argv:
        for fn in (metahub, topdecks):
            try: entries += fn(cfg) or []
            except Exception as e: problems.append(f'{fn.__name__}: {e}')
    merge(events() + entries)
    build()
    for p in problems: print('::error::' + p.replace('\n', ' '))
    sys.exit(2 if problems else 0)
