# Check the classification behind the exact count: in P(k; a_1..a_k) every minimal cut is either
# a transversal (one vertex per path, not all in L, not all in R) or the two path-neighbours of a
# run of consecutive internal vertices of one path, and G - S always has exactly two components.
import itertools, sys
def build(a):
    k = len(a); paths = []; n = 0
    for x in a:
        paths.append(list(range(n, n + x + 2))); n += x + 2
    adj = [0] * n
    def e(u, v): adj[u] |= 1 << v; adj[v] |= 1 << u
    for p in paths:
        for u, v in zip(p, p[1:]): e(u, v)
    for i in range(k):
        for j in range(i + 1, k):
            e(paths[i][0], paths[j][0]); e(paths[i][-1], paths[j][-1])
    return n, adj, paths
def comps(n, adj, S):
    rest = ((1 << n) - 1) & ~S; out = []
    while rest:
        c = rest & -rest; fr = c
        while fr:
            nb = 0
            while fr:
                b = fr & -fr; nb |= adj[b.bit_length() - 1]; fr ^= b
            fr = nb & rest & ~c; c |= fr
        out.append(c); rest &= ~c
    return out
def nbrs(adj, c):
    r = 0
    while c:
        b = c & -c; r |= adj[b.bit_length() - 1]; c ^= b
    return r
def check(a):
    n, adj, paths = build(a); k = len(a)
    Lm = sum(1 << p[0] for p in paths); Rm = sum(1 << p[-1] for p in paths)
    pm = [sum(1 << v for v in p) for p in paths]
    pos = {v: (i, j) for i, p in enumerate(paths) for j, v in enumerate(p)}
    tr = rn = 0
    for S in range(1, 1 << n):
        cs = comps(n, adj, S)
        if len(cs) < 2 or any((nbrs(adj, c) & S) != S for c in cs): continue
        assert len(cs) == 2, (a, S)
        cnt = [bin(S & m).count('1') for m in pm]
        if all(x == 1 for x in cnt):
            assert S != Lm and S != Rm; tr += 1
        else:
            assert sorted(cnt)[-1] == 2 and sum(cnt) == 2, (a, S)
            vs = [v for v in range(n) if S >> v & 1]
            assert abs(pos[vs[0]][1] - pos[vs[1]][1]) >= 2; rn += 1
    prod = 1
    for x in a: prod *= x + 2
    assert tr == prod - 2 and rn == sum(x * (x + 1) // 2 for x in a), (a, tr, rn)
    return n, tr, rn
def parts(total, k, lo=0):
    if k == 1:
        if total >= lo: yield (total,)
        return
    for x in range(lo, total // k + 1):
        for r in parts(total - x, k - 1, x): yield (x,) + r
N = int(sys.argv[1]) if len(sys.argv) > 1 else 13; m = 0
for n in range(4, N + 1):
    for k in range(2, n // 2 + 1):
        for a in parts(n - 2 * k, k):
            check(a); m += 1
print("classification holds for all %d graphs P(k; a) with 4 <= n <= %d" % (m, N))

def g6(s):
    n = ord(s[0]) - 63; bits = []
    for ch in s[1:]:
        x = ord(ch) - 63; bits += [(x >> i) & 1 for i in range(5, -1, -1)]
    adj = [0] * n; t = 0
    for j in range(1, n):
        for i in range(j):
            if bits[t]: adj[i] |= 1 << j; adj[j] |= 1 << i
            t += 1
    return n, adj
for code in ["DUW", "EEh_", "FCp`_", "G?qa`_", "H?qbCoq", "I?bB@`SIO", "J?b@dHQEki?"]:
    n, adj = g6(code); c = 0
    for S in range(1, 1 << n):
        cs = comps(n, adj, S)
        if len(cs) >= 2 and all((nbrs(adj, x) & S) == S for x in cs): c += 1
    print(code, n, c, "edges", sum(bin(x).count('1') for x in adj) // 2)
