"""Season benchmark: every Moto Bowl team, weeks 1-13, from cached matchup pages."""
import json, re, sys, statistics as st
from collections import defaultdict
from bs4 import BeautifulSoup

ROOT = __import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__))))
games = json.load(open(f'{ROOT}/cache/yahoo/season_w1-13.json'))
ME = 'Team Auto Pick'
SLOTS = {'QB': 1, 'RB': 2, 'WR': 3, 'TE': 1, 'K': 1, 'DEF': 1}
FLEX = ('RB', 'WR', 'TE')
INELIGIBLE = set()  # status on cached pages is as of fetch time, not that week; non-players score 0 anyway


def pts(p, key='fan_pts'):
    v = p.get(key)
    return float(v) if v not in (None, '', '-') else 0.0


def best_lineup(players, key):
    """Greedy fill by `key`, flex last; optimal for single-position players."""
    pool = [p for p in players if p.get('status') not in INELIGIBLE]
    chosen = []
    for pos, n in SLOTS.items():
        cands = sorted([p for p in pool if p['pos'] == pos], key=lambda p: -pts(p, key))
        chosen += cands[:n]
    rest = sorted([p for p in pool if p['pos'] in FLEX and p not in chosen], key=lambda p: -pts(p, key))
    chosen += rest[:1]
    return chosen


# ---- draft
soup = BeautifulSoup(open(f'{ROOT}/cache/yahoo/draft_round.html').read(), 'html.parser')
drafted = {}  # (team_name) -> set of keys; key = yahoo_id or 'DEF:XXX'
draft_round = {}
for rnd, table in enumerate(soup.find_all('table'), 1):
    for tr in table.find_all('tr'):
        cells = [c.get_text(' ', strip=True) for c in tr.find_all('td')]
        if len(cells) < 3:
            continue
        a = tr.find('a', href=re.compile(r'/nfl/players/\d+'))
        m = re.search(r'\((\w+) - (\w+)\)', ' '.join(cells))
        owner = cells[-1]
        if m and m.group(2) == 'DEF':
            key = 'DEF:' + m.group(1).upper()
        elif a:
            key = re.search(r'/players/(\d+)', a['href']).group(1)
        else:
            continue
        drafted.setdefault(owner, set()).add(key)
        draft_round[(owner, key)] = rnd

YAHOO_DEF = {'JAC': 'JAX', 'WSH': 'WAS', 'LA': 'LAR'}


def pkey(p):
    if p['pos'] == 'DEF':
        t = p['team'].upper()
        return 'DEF:' + {v: k for k, v in YAHOO_DEF.items()}.get(t, t), 'DEF:' + t
    return (p['yahoo_id'],)


def was_drafted(team, p):
    return any(k in drafted.get(team, set()) for k in pkey(p))


def rnd_of(team, p):
    for k in pkey(p):
        if (team, k) in draft_round:
            return draft_round[(team, k)]
    return None


# ---- per team-week
rows = []  # dicts per team-week
for g in games:
    for me, opp in (('a', 'b'), ('b', 'a')):
        s, o = g[me], g[opp]
        name = s['meta']['team_name']
        starters = [p for p in s['players'] if p['slot'] != 'BN']
        pf = float(s['meta']['fan_total'])
        opt = sum(pts(p) for p in best_lineup(s['players'], 'fan_pts'))
        projpick = best_lineup(s['players'], 'proj_pts')
        rows.append(dict(
            week=g['week'], team=name, pf=pf, pa=float(o['meta']['fan_total']),
            opt=opt, proj_lineup_actual=sum(pts(p) for p in projpick),
            proj_started=sum(pts(p, 'proj_pts') for p in starters),
            by_slot={sl: sum(pts(p) for p in starters if p['slot'] == sl) for sl in ('QB', 'RB', 'WR', 'TE', 'W/R/T', 'K', 'DEF')},
            drafted_pts=sum(pts(p) for p in starters if was_drafted(name, p)),
            added_pts=sum(pts(p) for p in starters if not was_drafted(name, p)),
            r13=sum(pts(p) for p in starters if (rnd_of(name, p) or 99) <= 3),
            r48=sum(pts(p) for p in starters if 4 <= (rnd_of(name, p) or 99) <= 8),
            r9=sum(pts(p) for p in starters if 9 <= (rnd_of(name, p) or 0) <= 16),
        ))

# sanity: my totals vs the weekly logs
mine = {r['week']: r['pf'] for r in rows if r['team'] == ME}
print('my weekly PF', [int(mine[w]) for w in sorted(mine)])
dsum = defaultdict(float)
for r in rows:
    assert abs(r['drafted_pts'] + r['added_pts'] - r['pf']) < 1.5, (r['team'], r['week'], r['drafted_pts'], r['added_pts'], r['pf'])


def table(weeks, label):
    R = [r for r in rows if r['week'] in weeks]
    teams = sorted({r['team'] for r in R})
    byweek = defaultdict(list)
    for r in R:
        byweek[r['week']].append(r)
    out = {}
    for t in teams:
        T = [r for r in R if r['team'] == t]
        n = len(T)
        w = sum(1 if r['pf'] > r['pa'] else 0.5 if r['pf'] == r['pa'] else 0 for r in T)
        ap_w = ap_l = 0.0
        ranks = []
        for r in T:
            others = [x['pf'] for x in byweek[r['week']] if x['team'] != t]
            ap_w += sum(1 for x in others if r['pf'] > x) + 0.5 * sum(1 for x in others if r['pf'] == x)
            ap_l += sum(1 for x in others if r['pf'] < x) + 0.5 * sum(1 for x in others if r['pf'] == x)
            ranks.append(1 + sum(1 for x in others if x > r['pf']))
        expw = ap_w / (ap_w + ap_l) * n
        out[t] = dict(
            n=n, w=w, l=n - w, pf=sum(r['pf'] for r in T), pa=sum(r['pa'] for r in T),
            ap=(ap_w, ap_l), expw=expw, luck=w - expw,
            opt=sum(r['opt'] for r in T),
            eff=sum(r['pf'] for r in T) / sum(r['opt'] for r in T),
            left=sum(r['opt'] - r['pf'] for r in T) / n,
            vs_proj_lineup=sum(r['pf'] - r['proj_lineup_actual'] for r in T) / n,
            act_minus_proj=sum(r['pf'] - r['proj_started'] for r in T) / n,
            drafted=sum(r['drafted_pts'] for r in T) / n, added=sum(r['added_pts'] for r in T) / n,
            r13=sum(r['r13'] for r in T) / n, r48=sum(r['r48'] for r in T) / n, r9=sum(r['r9'] for r in T) / n,
            slot={sl: sum(r['by_slot'][sl] for r in T) / n for sl in ('QB', 'RB', 'WR', 'TE', 'W/R/T', 'K', 'DEF')},
            ranks=ranks,
        )
    return out


def rk(d, key, rev=True):
    order = sorted(d, key=lambda t: -d[t][key] if rev else d[t][key])
    return {t: i + 1 for i, t in enumerate(order)}


def med(d, f):
    return st.median(f(v) for v in d.values())


for weeks, label in ((range(1, 14), 'weeks 1-13'), (range(1, 12), 'weeks 1-11'), (range(12, 14), 'weeks 12-13')):
    d = table(set(weeks), label)
    print(f'\n######## {label}')
    rpf, rpa, ropt, reff = rk(d, 'pf'), rk(d, 'pa'), rk(d, 'opt'), rk(d, 'eff')
    rvp = rk(d, 'vs_proj_lineup')
    print('| Team | W-L | PF (rk) | PF/wk | PA (rk) | All-play | Exp W | Luck | Optimal (rk) | Eff. (rk) | Left/wk | vs Yahoo-proj lineup /wk (rk) | Actual − proj /wk |')
    for t in sorted(d, key=lambda t: -d[t]['pf']):
        v = d[t]
        b = '**' if t == ME else ''
        wl = f"{v['w']:g}-{v['l']:g}"
        print(f"| {b}{t}{b} | {wl} | {v['pf']:.0f} ({rpf[t]}) | {v['pf']/v['n']:.1f} | {v['pa']:.0f} ({rpa[t]}) | {v['ap'][0]:g}-{v['ap'][1]:g} | {v['expw']:.1f} | {v['luck']:+.1f} | {v['opt']:.0f} ({ropt[t]}) | {v['eff']*100:.1f}% ({reff[t]}) | {v['left']:.1f} | {v['vs_proj_lineup']:+.1f} ({rvp[t]}) | {v['act_minus_proj']:+.1f} |")
    print('median eff', round(med(d, lambda v: v['eff']) * 100, 1), 'median left', round(med(d, lambda v: v['left']), 1),
          'median vs proj lineup', round(med(d, lambda v: v['vs_proj_lineup']), 1), 'median PF/wk', round(med(d, lambda v: v['pf'] / v['n']), 1))
    print('\n| Team | R1-3 | R4-8 | R9-16 | Drafted | Added | PF/wk |')
    for t in sorted(d, key=lambda t: -d[t]['drafted']):
        v = d[t]
        print(f"| {t} | {v['r13']:.1f} | {v['r48']:.1f} | {v['r9']:.1f} | {v['drafted']:.1f} | {v['added']:.1f} | {v['pf']/v['n']:.1f} |")
    print('median', *(round(med(d, lambda v, k=k: v[k]), 1) for k in ('r13', 'r48', 'r9', 'drafted', 'added')))
    print('\nslot /wk: mine vs median (my rank)')
    for sl in ('QB', 'RB', 'WR', 'TE', 'W/R/T', 'K', 'DEF'):
        vals = sorted((v['slot'][sl] for v in d.values()), reverse=True)
        m = d[ME]['slot'][sl]
        print(f"  {sl:6} {m:5.1f} vs {st.median(vals):5.1f}  rank {vals.index(m)+1}")
    print('my weekly ranks', d[ME]['ranks'])

print('\n#### my weeks')
print('| Wk | PF | Opp | Result | Rank | Optimal | Left | Yahoo-proj lineup | Mine − proj lineup | League median PF |')
for w in range(1, 14):
    r = [x for x in rows if x['team'] == ME and x['week'] == w][0]
    allpf = sorted(x['pf'] for x in rows if x['week'] == w)
    rank = 1 + sum(1 for x in allpf if x > r['pf'])
    res = 'W' if r['pf'] > r['pa'] else 'L' if r['pf'] < r['pa'] else 'T'
    print(f"| {w} | {r['pf']:.0f} | {r['pa']:.0f} | {res} | {rank} | {r['opt']:.0f} | {r['opt']-r['pf']:.0f} | {r['proj_lineup_actual']:.0f} | {r['pf']-r['proj_lineup_actual']:+.0f} | {st.median(allpf):.1f} |")
d = table(set(range(1, 14)), 'all')
print('median optimal/wk', st.median(v['opt'] / v['n'] for v in d.values()), 'mine', d[ME]['opt'] / 13)
print('actual-proj rank', sorted((v['act_minus_proj'] for v in d.values()), reverse=True).index(d[ME]['act_minus_proj']) + 1)
