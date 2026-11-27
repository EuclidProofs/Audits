"""How often does a random point set contain an empty convex 7-gon, by size?  Same detector as recheck.py,
stopping at the first one found.  Also exports one random 40-point set with an empty 7-gon, and plot data."""
import random, json, sys
from itertools import combinations
sys.path.insert(0, '.')
from recheck import orient, helsel, star7js

def has_empty7(pts, want=7):
    n = len(pts)
    empty = {}
    for a, b, c in combinations(range(n), 3):
        A, B, C = pts[a], pts[b], pts[c]
        o = orient(A, B, C)
        if o == 0: return None, None
        s = o > 0; ok = True
        for q in range(n):
            if q in (a, b, c): continue
            Q = pts[q]
            if (orient(A, B, Q) > 0) == s and (orient(B, C, Q) > 0) == s and (orient(C, A, Q) > 0) == s:
                ok = False; break
        empty[(a, b, c)] = ok
    best = [0]; found = [None]
    def ext(cur):
        if found[0] is not None: return
        best[0] = max(best[0], len(cur))
        if len(cur) == want: found[0] = list(cur); return
        start = cur[-1] + 1 if cur else 0
        for v in range(start, n):
            if all(empty[(x, y, v)] for x, y in combinations(cur, 2)):
                ext(cur + [v])
                if found[0] is not None: return
    ext([])
    return found[0], best[0]

random.seed(20261126)
TRIALS = 40
rows = []
for n in range(7, 41):
    hit = 0
    for t in range(TRIALS):
        pts = [(random.randrange(10**6), random.randrange(10**6)) for _ in range(n)]
        f, b = has_empty7(pts)
        if b is None: continue
        if f is not None: hit += 1
    rows.append((n, hit, TRIALS)); print(n, hit, TRIALS, flush=True)
# one random 40-point example for the picture
random.seed(216)
pts = [(random.randrange(1000), random.randrange(1000)) for _ in range(40)]
f, b = has_empty7(pts)
json.dump({'series': rows, 'example_pts': pts, 'example_hole': f}, open('series.json', 'w'))
print('example hole', f)
