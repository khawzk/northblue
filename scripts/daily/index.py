"""Deck index (指数): data/results.json + data/reports.json + data/metahub.json + data/lists.json -> rows used by the pages.
Weights, points and decay live in data/config.json. Results: one row per top finish at a major Asian event."""
import datetime as dt, os, re
from collections import defaultdict
from decks import AN, key, pnorm


TPL = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lists-base.tpl'), encoding='utf-8').read()
HAS_SECTION = set(re.findall(r'<section id="(\w+)"', TPL))


def build(D):
    cfg, lists, mh = D['config'], D['lists'], D['metahub']
    day = dt.date.fromisoformat
    res = []
    for r in D['results']:
        # an aggregator row for an event we already hold official results for is the same event under another name
        if r['src'] == 'optd' and any(o['src'] != 'optd' and o['tier'] == r['tier'] and o['country'] in (r['country'], '')
                                      and abs((day(o['date']) - day(r['date'])).days) <= 2 for o in D['results']): continue
        if r['player'] and any(o['deck'] == r['deck'] and o['tier'] == r['tier'] and pnorm(o['player']) == pnorm(r['player'])
                               and abs((day(o['date']) - day(r['date'])).days) <= 2 for o in res): continue
        res.append(r)
    last = max([r['date'] for r in res] + [x['iso'] for x in lists])
    Ld = day(last); rec_from = (Ld - dt.timedelta(days=6)).isoformat()
    ev, evr = defaultdict(list), defaultdict(list)
    for r in res:
        base = {1: 2}.get(r['place'], 0) if r['tier'] == '3v3' else cfg['points'][r['tier']].get(str(r['place']), 0)
        if not base: continue
        ev[(r['deck'], r['event'])].append(base * 0.5 ** ((Ld - day(r['date'])).days / cfg['half_life']))
        if r['date'] >= rec_from: evr[(r['deck'], r['event'])].append(base)
    pts, rp = defaultdict(float), defaultdict(float)
    for s, d in ((ev, pts), (evr, rp)):        # same deck, same event: best finish counts fully, other copies at extra_copies
        for (k, _), xs in s.items():
            xs.sort(reverse=True); d[k] += xs[0] + cfg['extra_copies'] * sum(xs[1:])
    share = defaultdict(float); tot = sum(x[3] for x in mh['top'])
    for lid, _, _, n in mh['top']:
        if key(lid): share[key(lid)] += n / tot
    nl = defaultdict(int)
    for x in lists: nl[x['d']] += 1
    rep = D['reports']['decks']
    mx, mr, ms = max(pts.values()), max(rp.values(), default=0), max(share.values())
    rows = []
    for d in sorted(set(nl) | set(pts) | set(rep)):
        if not nl[d] and AN[d] not in HAS_SECTION: continue      # nothing to show yet
        w, g = rep.get(d, (0, 0)); K = cfg['cap_k']
        cap = (w + K) / (g + 2 * K) if g else None
        s_res, s_pr = pts[d] / mx * 100, share[d] / ms * 100
        s_cap = max(0, min(100, (cap - .4) / .4 * 100)) if g else 50
        a, b, c = cfg['weights']
        rows.append(dict(deck=d, idx=round(a * s_res + b * s_cap + c * s_pr), s_res=round(s_res), pts=pts[d], pw=w, pg=g,
                         s_cap=round(s_cap), s_pr=round(s_pr), s_rec=round(rp[d] / mr * 100) if mr else 0, nl=nl[d], og=0, ow=0, orel=None, conf='低'))
    rows.sort(key=lambda r: (-r['idx'], -r['pts'], -r['nl']))
    return dict(rows=rows, reports=D['reports']['reports'], nlists=len(lists), last=last, rec_from=rec_from,
                mh_from=mh['from'], mh_to=mh['updated'], mh_games=mh['games'])
