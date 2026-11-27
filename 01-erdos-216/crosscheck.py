"""Second, independently written search for empty convex 7-gons.

recheck.py decides emptiness through triangles. This file does it a different way: it walks
every 7-subset, builds the convex hull with a monotone chain, requires all 7 points on the
hull and no other point strictly inside. The two methods are then compared on random sets,
and this one is run on Horton sets as well.

Run:  python3 crosscheck.py
"""
import random
from itertools import combinations


def orient(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def hull(points):
    pts = sorted(points)
    lower = []
    for p in pts:
        while len(lower) >= 2 and orient(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper = []
    for p in reversed(pts):
        while len(upper) >= 2 and orient(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


def inside(h, q):
    return all(orient(h[i], h[(i + 1) % len(h)], q) > 0 for i in range(len(h)))


def has_empty_kgon_by_hull(pts, k=7):
    for subset in combinations(pts, k):
        h = hull(list(subset))
        if len(h) != k:
            continue
        if any(inside(h, q) for q in pts if q not in subset):
            continue
        return True
    return False


def has_empty_kgon_by_triangles(pts, k=7):
    n = len(pts)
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
    found = [False]

    def extend(cur):
        if found[0]:
            return
        if len(cur) == k:
            found[0] = True
            return
        for v in range(cur[-1] + 1 if cur else 0, n):
            if all(empty[(x, y, v)] for x, y in combinations(cur, 2)):
                extend(cur + [v])

    extend([])
    return found[0]


def horton(n):
    """The explicit integer construction used by proof C (IamMikeHelsel/lean-erdos-proofs)."""
    c = 2 ** (n + 1) + 3

    def hy(k, i):
        return 0 if k == 0 else (i % 2) * c ** k + hy(k - 1, i // 2)

    return [(i, hy(n, i)) for i in range(n)]


if __name__ == '__main__':
    random.seed(7)
    agree = disagree = with_hole = 0
    for _ in range(120):
        n = random.randrange(8, 15)
        pts = [(random.randrange(10 ** 4), random.randrange(10 ** 4)) for _ in range(n)]
        if len(set(pts)) < n or any(orient(a, b, c) == 0 for a, b, c in combinations(pts, 3)):
            continue
        a, b = has_empty_kgon_by_hull(pts), has_empty_kgon_by_triangles(pts)
        with_hole += a
        if a == b:
            agree += 1
        else:
            disagree += 1
    print('random sets compared', agree + disagree, '| agree', agree, '| disagree', disagree, '| with an empty 7-gon', with_hole)
    for n in (10, 14, 16, 18):
        print('Horton set, %d points: empty 7-gon found by the hull method:' % n, has_empty_kgon_by_hull(horton(n)))
