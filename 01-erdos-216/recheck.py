"""Independent recomputation for the Erdos #216 audit.

Rebuilds the explicit point sets used by two of the Lean proofs and checks, with exact
integer arithmetic and code that shares nothing with those proofs:
  * no three points are collinear;
  * there is no empty convex 7-gon (7 points in convex position, no point of the set
    strictly inside their hull).
In general position, 7 points form an empty convex 7-gon exactly when every triangle spanned
by three of them has no point of the set strictly inside it (Caratheodory in the plane).
This is evidence about the constructions for small N. It is not a proof for all N.
"""
import sys, random
from fractions import Fraction
from itertools import combinations

def orient(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])

def analyse(pts, want=7):
    n = len(pts)
    for a, b, c in combinations(range(n), 3):
        if orient(pts[a], pts[b], pts[c]) == 0:
            return {'general_position': False, 'collinear': (a, b, c)}
    empty = {}
    for a, b, c in combinations(range(n), 3):
        A, B, C = pts[a], pts[b], pts[c]
        s = orient(A, B, C) > 0
        ok = True
        for q in range(n):
            if q in (a, b, c):
                continue
            Q = pts[q]
            if (orient(A, B, Q) > 0) == s and (orient(B, C, Q) > 0) == s and (orient(C, A, Q) > 0) == s:
                ok = False
                break
        empty[(a, b, c)] = ok
    # grow index sets (increasing order) in which every triple is an empty triangle
    best = 0
    count_want = 0
    def ext(cur):
        nonlocal best, count_want
        best = max(best, len(cur))
        if len(cur) == want:
            count_want += 1
            return                      # only need to know whether size `want` is reached
        start = cur[-1] + 1 if cur else 0
        for v in range(start, n):
            if all(empty[(x, y, v)] for x, y in combinations(cur, 2)):
                ext(cur + [v])
    ext([])
    return {'general_position': True, 'largest_empty_convex_up_to_%d' % want: best, 'count_%d' % want: count_want}

def star7js(n):
    B = 2*n + 3
    def y(i):
        return Fraction(0) if i == 0 else Fraction(i % 2) + y(i // 2) / B
    return [(Fraction(i), y(i)) for i in range(n)]

def helsel(N):
    c = 2**(N+1) + 3
    def hy(k, i):
        return 0 if k == 0 else (i % 2) * c**k + hy(k-1, i // 2)
    return [(i, hy(N, i)) for i in range(N)]

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'controls':
        par = [(i, i*i) for i in range(9)]                       # 9 points on a parabola: C(9,7)=36 empty 7-gons
        print('parabola9', analyse(par))
        print('collinear', analyse([(0,0),(1,1),(2,2),(0,5)]))
        random.seed(216)
        for t in range(3):
            pts = [(random.randrange(10**6), random.randrange(10**6)) for _ in range(40)]
            print('random40', t, analyse(pts))
        # a Horton-type set with the lift direction scrambled should usually break the property
        bad = helsel(24); bad = [(x, y if x % 4 else -y) for x, y in bad]
        print('scrambled24', analyse(bad))
    else:
        lo, hi = int(sys.argv[2]), int(sys.argv[3])
        f = {'star7js': star7js, 'helsel': helsel}[mode]
        for n in range(lo, hi + 1):
            r = analyse(f(n))
            print(mode, 'N=%d' % n, r, flush=True)
