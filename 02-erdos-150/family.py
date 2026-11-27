"""Family F(k; a_1..a_k): two k-cliques joined by k vertex-disjoint paths, the i-th with a_i internal
vertices (a_i = 0 means a direct edge). k = 1 is a path, k = 2 is a cycle."""
import subprocess, itertools, sys
def g6enc(n, E):
    A = [[0]*n for _ in range(n)]
    for a, b in E: A[a][b] = A[b][a] = 1
    bits = [A[i][j] for j in range(1, n) for i in range(j)]
    while len(bits) % 6: bits.append(0)
    return chr(n + 63) + "".join(chr(63 + int("".join(map(str, bits[k:k+6])), 2)) for k in range(0, len(bits), 6))
def fam(k, a):
    E = [(i, j) for i in range(k) for j in range(i + 1, k)] + [(k + i, k + j) for i in range(k) for j in range(i + 1, k)]
    nxt = 2 * k
    for i in range(k):
        prev = i
        for _ in range(a[i]):
            E.append((prev, nxt)); prev = nxt; nxt += 1
        E.append((prev, k + i))
    return nxt, E
def parts(total, k, lo=0):
    if k == 1:
        if total >= lo: yield (total,)
        return
    for x in range(lo, total // k + 1):
        for rest in parts(total - x, k - 1, x): yield (x,) + rest

def bound(a):
    """The lower bound of section 3: transversals plus runs."""
    p = 1
    for x in a: p *= x + 2
    return p - 2 + sum(x * (x + 1) // 2 for x in a)

if __name__ == "__main__":
    # usage: python family.py ./cuts150 [max_n]
    prog = sys.argv[1] if len(sys.argv) > 1 else "./cuts150"
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 14
    exhaustive = {5: 5, 6: 9, 7: 14, 8: 20, 9: 28, 10: 39, 11: 55}
    members = equal = 0
    for n in range(5, N + 1):
        best = (0, None, None)
        for k in range(2, n // 2 + 1):
            for a in parts(n - 2 * k, k):
                nn, E = fam(k, a)
                out = subprocess.run([prog], input=g6enc(nn, E) + "\n", capture_output=True, text=True).stdout
                c = int(out.split(" c=")[1].split()[0])
                assert bound(a) <= c, (k, a, bound(a), c)
                members += 1; equal += bound(a) == c
                if c > best[0]: best = (c, k, a)
        note = f"   exhaustive maximum {exhaustive[n]}" if n in exhaustive else ""
        print(f"n={n}: best in family = {best[0]}  P({best[1]}; {', '.join(map(str, best[2]))})  bound = {bound(best[2])}{note}")
    print(f"family members checked: {members}; bound <= count for all; bound = count for {equal}")
    for k in range(3, 8):
        for name, a in (("3k", (1,) * k), ("3k-1", (0,) + (1,) * (k - 1)), ("3k+1", (1,) * (k - 1) + (2,))):
            nn, E = fam(k, a)
            out = subprocess.run([prog], input=g6enc(nn, E) + "\n", capture_output=True, text=True).stdout
            c = int(out.split(" c=")[1].split()[0])
            print(f"series n={name}, k={k}, n={nn}: count = {c}, bound = {bound(a)}")
