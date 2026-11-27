import sys
n = int(sys.argv[1])
for line in open(sys.argv[2]):
    adj = list(map(int, line.split()))
    bits = [(adj[i] >> j) & 1 for j in range(1, n) for i in range(j)]
    while len(bits) % 6: bits.append(0)
    s = chr(n + 63) + "".join(chr(63 + int("".join(map(str, bits[k:k+6])), 2)) for k in range(0, len(bits), 6))
    print(s)
