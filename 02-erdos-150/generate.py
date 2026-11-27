import sys, pynauty
def canon(n, adj):
    g = pynauty.Graph(n, adjacency_dict={i: [j for j in range(n) if (adj[i] >> j) & 1] for i in range(n)})
    return pynauty.certificate(g)
N = int(sys.argv[1])
level = {canon(1, [0]): [0]}
for n in range(2, N + 1):
    nxt = {}
    for adj in level.values():
        for nbrs in range(1 << (n - 1)):
            a = [adj[i] | (((nbrs >> i) & 1) << (n - 1)) for i in range(n - 1)] + [nbrs]
            key = canon(n, a)
            if key not in nxt: nxt[key] = a
    level = nxt
    sys.stderr.write(f"n={n}: {len(level)} graphs\n")
with open(f"graphs{N}.txt", "w") as f:
    for a in level.values(): f.write(" ".join(map(str, a)) + "\n")
