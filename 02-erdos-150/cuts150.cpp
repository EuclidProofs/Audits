// Erdős problem 150: exact small values by exhaustive search.
// Reads graphs in graph6 format on stdin (for example from nauty's geng) and reports
//   c(n)  = max number of inclusion-minimal vertex cuts (Erdős's "minimal cuts"; the empty set
//           counts for a disconnected graph, as in the formal-conjectures definition)
//   sep   = max number of minimal separators (minimal (u,v)-separators for some pair u,v)
//   g     = max over graphs and pairs u,v of the number of minimal (u,v)-separators
// A set S is an inclusion-minimal cut iff G-S has >= 2 components and all of them are full
// (every vertex of S has a neighbour in the component); it is a minimal (u,v)-separator iff
// u and v lie in two different full components of G-S.
#include <cstdio>
#include <cstdint>
#include <cstring>
#include <string>
using namespace std;
int main() {
    char line[256]; int n = 0;
    unsigned long long graphs = 0, bc = 0, bs = 0, bg = 0, tc = 0;
    string gc, gs, gg; int gu = 0, gv = 0;
    static unsigned long long mc[32][32];
    while (fgets(line, sizeof line, stdin)) {
        int len = strlen(line); while (len && (line[len-1] == '\n' || line[len-1] == '\r')) line[--len] = 0;
        if (!len) continue;
        n = line[0] - 63; uint32_t adj[32] = {0}; int pos = 1, bit = 5;
        for (int j = 1; j < n; j++) for (int i = 0; i < j; i++) {
            if ((line[pos] - 63) >> bit & 1) { adj[i] |= 1u << j; adj[j] |= 1u << i; }
            if (--bit < 0) { bit = 5; pos++; }
        }
        graphs++;
        uint32_t full = (1u << n) - 1; unsigned long long incl = 0, sep = 0;
        for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) mc[i][j] = 0;
        for (uint32_t S = 0; S <= full; S++) {
            uint32_t rest = full & ~S, todo = rest, fc[32]; int comps = 0, nf = 0;
            while (todo) {
                uint32_t c = todo & -todo, fr = c, nb = 0;
                while (fr) { int u = __builtin_ctz(fr); fr &= fr - 1; nb |= adj[u];
                             uint32_t nw = adj[u] & rest & ~c; c |= nw; fr |= nw; }
                todo &= ~c; comps++; if ((nb & S) == S) fc[nf++] = c;
            }
            if (comps >= 2 && nf == comps) incl++;
            if (nf >= 2) {
                sep++;
                for (int a = 0; a < nf; a++) for (int b = a + 1; b < nf; b++) {
                    int u = __builtin_ctz(fc[a]), v = __builtin_ctz(fc[b]);   // one representative pair
                    // all pairs (x in fc[a], y in fc[b]) have S as a minimal separator
                    uint32_t A = fc[a]; while (A) { int x = __builtin_ctz(A); A &= A - 1;
                        uint32_t B = fc[b]; while (B) { int y = __builtin_ctz(B); B &= B - 1;
                            if (x < y) mc[x][y]++; else mc[y][x]++; } }
                    (void)u; (void)v;
                }
            }
        }
        if (incl > bc) { bc = incl; gc = line; tc = 1; } else if (incl == bc) tc++;
        if (sep > bs) { bs = sep; gs = line; }
        for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++)
            if (mc[i][j] > bg) { bg = mc[i][j]; gg = line; gu = i; gv = j; }
    }
    printf("n=%d graphs=%llu c=%llu ties=%llu cgraph=%s sep=%llu sepgraph=%s g=%llu ggraph=%s u=%d v=%d\n",
           n, graphs, bc, tc, gc.c_str(), bs, gs.c_str(), bg, gg.c_str(), gu, gv);
}
