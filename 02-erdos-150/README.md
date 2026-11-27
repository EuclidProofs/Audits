# 02 · Erdős problem 150: exact small values and a lower bound

A minimal cut of a graph is a set of vertices whose removal disconnects the graph, with no
proper subset that also disconnects it. Let c(n) be the largest number of minimal cuts a graph
on n vertices can have. Erdős problem 150 asks how fast c(n) grows.

This note records exact values of c(n) for n ≤ 11, the graphs that attain them, and a lower
bound for every n that those graphs suggest. It started as an audit of the formal statement of
the problem in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/150.lean).

The same material written up as a short paper: [paper/erdos150.pdf](paper/erdos150.pdf)
(LaTeX source alongside).

## What is not ours

- **The 5-cycle observation.** In 1988 Erdős wrote that Seymour had shown c(3m+2) ≥ 3^m and
  that perhaps equality holds. It fails at m = 1: the 5-cycle has 5 minimal cuts and 3^1 = 3.
  This was reported by `coreyolson` in formal-conjectures
  [issue 8272](https://github.com/google-deepmind/formal-conjectures/issues/8272), three days
  before we looked. We found it independently and claim nothing for it.
- **The growth rate.** The main question was settled by Fomin, Kratsch, Todinca and Villanger
  (2008) and independently by Bradač (2024). The best known bounds are due to Fomin and
  Villanger (2012) and Gaspers and Mackenzie (2018).
- **The two-endpoint search up to 10 vertices.** Bradač (arXiv 2409.02974) reports that a search
  of all graphs on up to 10 vertices found none that beats Seymour's construction for cuts
  separating two fixed vertices. The first version of this note listed that under our own
  additions. That was wrong, and it is corrected here. Our numbers in section 5 agree with his
  statement, give the exact values, and go one vertex further.
- **The graphs themselves.** Prisms with subdivided rungs appear in the literature on minimal
  separators as graphs that have many of them (for example arXiv 1912.11246).

## What we add

We found no record of the following. That is a statement about where we looked (listed at the
end), not a claim to be first.

### 1. Exact values of c(n) for 3 ≤ n ≤ 11

| n | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| c(n) | 1 | 2 | 5 | 9 | 14 | 20 | 28 | 39 | 55 |
| cycle C_n, n(n−3)/2 | 0 | 2 | 5 | 9 | 14 | 20 | 27 | 35 | 44 |
| graphs checked | 4 | 11 | 34 | 156 | 1,044 | 12,346 | 274,668 | 12,005,168 | 1,018,997,864 |

### 2. The best graph is unique for 5 ≤ n ≤ 11, and it is always a subdivided prism

Write P(k; a_1, …, a_k) for two cliques on k vertices joined by k vertex-disjoint paths, where
the i-th path has a_i internal vertices and a_i = 0 means a single edge. For k = 2 this is a
cycle. For every n from 5 to 11 exactly one graph attains c(n), and it is one of these.

| n | c(n) | best graph | graph6 |
| --- | --- | --- | --- |
| 5 | 5 | P(2; 0, 1), the 5-cycle | `DUW` |
| 6 | 9 | P(2; 0, 2), the 6-cycle | `EEh_` |
| 7 | 14 | P(2; 0, 3), the 7-cycle | ``FCp`_`` |
| 8 | 20 | P(2; 0, 4), the 8-cycle | ``G?qa`_`` |
| 9 | 28 | P(3; 1, 1, 1) | `H?qbCoq` |
| 10 | 39 | P(3; 1, 1, 2) | ``I?bB@`SIO`` |
| 11 | 55 | P(4; 0, 1, 1, 1) | `J?b@dHQEki?` |

So the cycle stops being best at n = 9, two triangles joined by three paths take over, and at
n = 11 they give way to two 4-cliques joined by four paths.

### 3. An exact count for the family, and a lower bound for every n

**Claim.** For k ≥ 2 and a_1, …, a_k ≥ 0, the graph P(k; a_1, …, a_k) on n = 2k + a_1 + … + a_k
vertices has exactly

    (a_1 + 2)(a_2 + 2)…(a_k + 2) − 2 + Σ a_i (a_i + 1) / 2

minimal cuts.

*Proof.* Call the cliques L and R, and let path i run from L_i to R_i. We use the fact that a
set S is a minimal cut as soon as G − S has exactly two components and every vertex of S has a
neighbour in both: then removing any proper subset of S leaves a vertex that joins the two.

*First kind.* Take one vertex t_i from each path, endpoints allowed, not all in L and not all
in R. Removing them cuts each path into a left part and a right part. The left parts together
form a set X: it is non-empty because some t_i is not in L, and connected because every
non-empty left part contains its vertex of the clique L. The right parts form Y in the same
way. There is no edge between X and Y. Each t_i has a neighbour in both: if t_i is an internal
vertex its two neighbours on the path lie in X and in Y; if t_i = L_i its neighbour along the
path lies in Y, and it is adjacent to every vertex of L that remains, which lies in X; the case
t_i = R_i is symmetric. There are (a_1 + 2)…(a_k + 2) − 2 such sets.

*Second kind.* Take a run I of consecutive internal vertices on one path and let S be the two
vertices next to the run on that path. Then G − S has the components I and everything else,
which stays connected through the other paths, and both vertices of S have a neighbour in each.
A path with a internal vertices has a(a + 1)/2 runs. These sets have two vertices on one path,
so they differ from the first kind and from each other.

*There are no others.* Let S be a minimal cut. Every vertex of S has a neighbour in every
component of G − S. An internal vertex has two neighbours. The neighbours of L_i are its
neighbour on path i and the rest of L, and what remains of L is a clique, so it sits in one
component; the same for R_i. So the neighbours of a vertex of S meet at most two components:
G − S has exactly two components, and no two vertices of S are next to each other on a path.
If some path holds two vertices of S, take two with no vertex of S between them. The stretch
between them is non-empty, connected and has no other neighbours, so it is a whole component;
every vertex of S must touch it, so S is just those two vertices, a set of the second kind.
Otherwise each path holds at most one vertex of S. If a path held none, its two ends would be
in one component, and so would every remaining vertex of L and R and everything hanging off
them, leaving no second component. So S has exactly one vertex on each path, and it is not all
of L or all of R because removing L or R leaves a connected graph. That is a set of the first
kind. ∎

`classify.py` checks this description set by set on every graph of the family with at most
16 vertices.

**Consequences.** Taking all a_i equal to 1, with one path changed to length 0 or 2 as needed:

| n | bound | graph |
| --- | --- | --- |
| 3k | c(n) ≥ 3^k + k − 2 | P(k; 1, …, 1) |
| 3k + 1 | c(n) ≥ 4·3^(k−1) + k | P(k; 1, …, 1, 2) |
| 3k + 2 | c(n) ≥ 2·3^k + k − 2 | P(k + 1; 0, 1, …, 1) |

In particular **c(3m+2) ≥ 2·3^m + m − 2 for every m ≥ 1**. The case m = 1 is the 5-cycle.

What this bound adds is the factor of two, and it is worth being exact about that. Seymour's
graph (m paths with three inner vertices between two endpoints) already has more than 3^m
minimal cuts once m ≥ 2: besides the 3^m sets with one vertex from each path, every pair of
non-adjacent vertices on one path is a minimal cut, which gives 3^m + 5m + 1 in total
(checked by enumeration for 2 ≤ m ≤ 6: 20, 43, 102, 269, 760). So the guess c(3m+2) = 3^m fails
for every m for a simple reason, and the real question is how large c(n) is. From m = 3 on
our graphs beat Seymour's, and the ratio tends to two: 55 against 43 on 11 points, 164
against 102 on 14, 489 against 269 on 17. (At m = 2 Seymour's graph is the 8-cycle, which is
the best graph on 8 points.)

The count for prisms with no extra vertices on the rungs, 2^k − 2, is known (Chudnovsky,
Pilipczuk, Pilipczuk and Thomassé, arXiv:1903.04761). Our formula extends it to rungs with
any number of inner vertices.

**How good is the bound?** The best value of the formula over all k and a_i equals c(n) for
every n from 5 to 11. For n = 12 to 14 it gives c(12) ≥ 83, c(13) ≥ 112 and c(14) ≥ 164. We do
not know whether equality continues. If the Gaspers–Mackenzie lower bound carries over from
minimal separators to minimal cuts, it cannot continue for all n, because that bound grows
slightly faster than 3^(n/3).

The leading terms 3^k, 4·3^(k−1) and 2·3^k are the Moon–Moser numbers, the largest number of
maximal cliques in a graph on 3k, 3k + 1 and 3k + 2 vertices.

### 4. For n ≤ 11 the two usual definitions give the same maximum

A minimal separator, in the sense used in the algorithms literature, is a set that is a minimal
(u, v)-separator for some pair u, v. Every minimal cut is a minimal separator, but not the
other way round. The largest number of minimal separators equals c(n) for every n ≤ 11.

### 5. Two fixed endpoints

Let g(k) be the largest number of minimal cuts separating two given vertices u and v in a graph
with k other vertices.

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| g(k) | 1 | 2 | 3 | 4 | 6 | 9 | 12 | 18 | 27 |

These are the largest products of positive integers summing to k, which is what disjoint paths
between u and v give. For k ≤ 8 this is the outcome Bradač reports. The exact values, and
k = 9, are ours.

## Conventions

- Graphs are simple and undirected. All graphs on n vertices are checked, connected or not.
- The empty set counts as a minimal cut of a disconnected graph, as in the formal-conjectures
  definition. This does not change any value for n ≥ 3.
- A set S is a minimal cut exactly when G − S has at least two components and every vertex of S
  has a neighbour in every one of them. S is a minimal (u, v)-separator exactly when u and v lie
  in two different components with that property. `cuts150.cpp` uses these characterisations.

## How it was checked

| Check | Label |
| --- | --- |
| Erdős's definition and guess, against his 1988 paper (p. 81) | read |
| Number of graphs generated for each n, against the known counts 4, 11, 34, 156, 1044, 12346, 274668, 12005168, 1018997864 | recomputed |
| c(n) and g(k) for n ≤ 11 with `cuts150.cpp`. For n ≤ 9 the graphs come from `generate.py`; for n = 10 and 11 from nauty's `geng`, in ten parts | recomputed |
| The same values of c(n) and g(k) for n ≤ 11 with `bydefinition.cpp`, which tests every proper subset directly from the definitions and does not use the characterisation. For n = 10 and n = 11 the two programs agree on each of the ten parts: same number of graphs, same c, same g | recomputed |
| sep(n) (section 4) and the uniqueness of the best graph (section 2): `cuts150.cpp` only. The second program does not record them | recomputed, one program |
| c(n) for n ≤ 7 with a third program over an independent list of graphs (the networkx graph atlas) | recomputed |
| The count for the family: proof above. `family.py` compares the formula with direct enumeration on all 120 graphs of the family with 5 ≤ n ≤ 14 and on the three series up to n = 22; `classify.py` confirms the description of the minimal cuts, set by set, on every graph of the family with at most 16 vertices | recomputed |
| The graph6 codes in section 2: decoded and recounted by `classify.py` (5, 9, 14, 20, 28, 39, 55) | recomputed |

## Reproduce it

For n ≤ 9, with graphs generated by our own script:

    pip install pynauty
    python generate.py 9                 # writes graphs9.txt, every graph on 9 vertices
    c++ -O2 -o cuts150 cuts150.cpp
    c++ -O2 -o bydefinition bydefinition.cpp
    python to_graph6.py 9 graphs9.txt | ./cuts150
    python to_graph6.py 9 graphs9.txt | ./bydefinition

For n = 10 and 11, with [nauty](https://pallini.di.uniroma1.it/) installed, in ten parts:

    for r in 0 1 2 3 4 5 6 7 8 9; do geng -q 10 $r/10 | ./cuts150; done
    for r in 0 1 2 3 4 5 6 7 8 9; do geng -q 11 $r/10 | ./cuts150; done
    for r in 0 1 2 3 4 5 6 7 8 9; do geng -q 11 $r/10 | ./bydefinition; done

On a ten-core laptop with the parts side by side, n = 10 takes a minute or two and n = 11 under
an hour with `cuts150` and about two hours with `bydefinition`. The answer is the largest value over the ten lines, and the graph counts add up
to 12,005,168 and 1,018,997,864.

For the family of section 3:

    python family.py ./cuts150 14
    python classify.py 16

The output of every run is in [results/](results/).

## Where we looked

The Erdős problems page for 150 and its comments; Erdős's 1988 paper; Bradač (arXiv
2409.02974); the arXiv version of Gaspers and Mackenzie (1503.01203) and the abstract of the
journal version; a 2021 thesis on the number of minimal separators; the OEIS, for
1, 2, 5, 9, 14, 20, 28 (no match) and 5, 9, 14, 20, 28 (two unrelated sequences);
formal-conjectures, its pull requests and issue 8272, read to the end. We could not read the
full journal version of Gaspers and Mackenzie.

If any of this is already in the literature, tell us and we will add the reference.

## Changes

- Version 3: the formula of section 3 is now proved to be the exact number of minimal cuts of
  the family, not only a lower bound; graph6 codes added to the paper.
- Version 2: n = 11, checked by both programs over all 1,018,997,864 graphs; the family of
  section 2 and the bound of section 3; the count 3^m + 5m + 1 for Seymour's graph and the
  comparison with it; the known count 2^k − 2 for prisms is credited; the two-endpoint search
  for n ≤ 10 is now credited to Bradač, whose paper already reports it; the paper in `paper/`.
- Version 1: exact values for n ≤ 10.

The search code and this note were written with Claude (Anthropic), and run and checked by the
EUCLID team.
