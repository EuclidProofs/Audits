// Independent check straight from the definitions, with no use of "full components".
//   c: T is a minimal cut if G-T is disconnected and G-S is connected for every proper subset S of T.
//      (G-T "disconnected" = at least two components; the empty graph and one vertex are connected.)
//   g: T (avoiding u,v) is a minimal (u,v)-separator if u,v are in different components of G-T and
//      in the same component of G-S for every proper subset S of T.
// Reads graph6 on stdin. Slower than cuts150.cpp; works for n <= 12.
#include <cstdio>
#include <cstdint>
#include <cstring>
#include <vector>
using namespace std;
int main() {
    char line[256]; int n = 0; unsigned long long graphs = 0, bc = 0, bg = 0;
    while (fgets(line, sizeof line, stdin)) {
        int len = strlen(line); while (len && (line[len-1] == '\n' || line[len-1] == '\r')) line[--len] = 0;
        if (!len) continue;
        n = line[0] - 63; uint32_t adj[16] = {0}; int pos = 1, bit = 5;
        for (int j = 1; j < n; j++) for (int i = 0; i < j; i++) {
            if ((line[pos] - 63) >> bit & 1) { adj[i] |= 1u << j; adj[j] |= 1u << i; }
            if (--bit < 0) { bit = 5; pos++; }
        }
        graphs++;
        uint32_t full = (1u << n) - 1;
        // comp[T][v] = component (bitmask) of v in G-T, 0 if v in T
        static uint32_t comp[1 << 12][12]; static bool disc[1 << 12];
        for (uint32_t T = 0; T <= full; T++) {
            uint32_t rest = full & ~T, todo = rest; int k = 0;
            for (int v = 0; v < n; v++) comp[T][v] = 0;
            while (todo) {
                uint32_t c = todo & -todo, fr = c;
                while (fr) { int u = __builtin_ctz(fr); fr &= fr - 1;
                             uint32_t nw = adj[u] & rest & ~c; c |= nw; fr |= nw; }
                todo &= ~c; k++;
                uint32_t m = c; while (m) { int v = __builtin_ctz(m); m &= m - 1; comp[T][v] = c; }
            }
            disc[T] = k >= 2;
        }
        unsigned long long c = 0;
        for (uint32_t T = 0; T <= full; T++) if (disc[T]) {
            bool minimal = true;
            for (uint32_t S = (T - 1) & T; ; S = (S - 1) & T) {      // all proper subsets of T
                if (T == 0) break;
                if (disc[S]) { minimal = false; break; }
                if (S == 0) break;
            }
            c += minimal;
        }
        if (c > bc) bc = c;
        for (int u = 0; u < n; u++) for (int v = u + 1; v < n; v++) {
            unsigned long long cnt = 0; uint32_t others = full & ~(1u << u) & ~(1u << v);
            for (uint32_t T = others; ; T = (T - 1) & others) {
                if (!(comp[T][u] >> v & 1)) {                         // T separates u and v
                    bool minimal = true;
                    if (T) for (uint32_t S = (T - 1) & T; ; S = (S - 1) & T) {
                        if (!(comp[S][u] >> v & 1)) { minimal = false; break; }
                        if (S == 0) break;
                    }
                    cnt += minimal;
                }
                if (T == 0) break;
            }
            if (cnt > bg) bg = cnt;
        }
    }
    printf("n=%d graphs=%llu  by definition: c=%llu  g=%llu\n", n, graphs, bc, bg);
}
