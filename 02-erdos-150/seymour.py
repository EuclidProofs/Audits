import itertools, sys
def count(n, adj):
    full_all = 0; sepc = 0
    for S in range(1 << n):
        rest = ((1 << n) - 1) & ~S
        if rest == 0: continue
        comps = []; r = rest
        while r:
            v = r & -r; comp = v; fr = v
            while fr:
                nb = 0; f = fr
                while f:
                    b = f & -f; nb |= adj[b.bit_length() - 1]; f ^= b
                fr = nb & rest & ~comp; comp |= fr
            comps.append(comp); r &= ~comp
        if len(comps) < 2: continue
        nf = 0
        for c in comps:
            nbr = 0; f = c
            while f:
                b = f & -f; nbr |= adj[b.bit_length() - 1]; f ^= b
            if (nbr & S) == S: nf += 1
        if nf == len(comps): full_all += 1
        if nf >= 2: sepc += 1
    return full_all, sepc
def melon(m, L=3):
    n = 2 + L * m; adj = [0] * n
    def e(u, v): adj[u] |= 1 << v; adj[v] |= 1 << u
    for j in range(m):
        p = [0] + [2 + L * j + i for i in range(L)] + [1]
        for x, y in zip(p, p[1:]): e(x, y)
    return n, adj
for m in range(2, 7):
    n, adj = melon(m)
    c, s = count(n, adj)
    print("melon m=%d n=%d cuts=%d seps=%d  3^m=%d  3^m+5m+1=%d  ours=%d" % (m, n, c, s, 3**m, 3**m + 5*m + 1, 2*3**m + m - 2))
