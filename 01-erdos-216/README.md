# Audit 01: three Lean proofs of Erdős problem 216

This folder holds everything needed to repeat our audit of three independent Lean 4
formalisations of Horton's theorem (1983): for every N there is a set of N points in the
plane, no three on a line, with no empty convex 7-gon.

The mathematics is Horton's. The Lean proofs belong to their authors. We wrote none of it.
This audit checks their work. It proves nothing new.

## What was audited

| | Repository | Version | Lean |
| --- | --- | --- | --- |
| A | tester-lean/jsp-000198-horton-lean | `313363e` | 4.34.0 |
| B | star7js/erdos-lean | `a8bbb56` | 4.36.0 |
| C | IamMikeHelsel/lean-erdos-proofs | `7915ff4` | 4.35.0 |

## The four checks

1. **Right question.** Each formal statement was read against Horton's theorem: no three
   points collinear, convex position, exactly N points for every N, and the meaning of
   "empty". Done by reading. All three match.
2. **No shortcuts.** `scan.sh` counts 18 patterns that can make an unproved statement look
   proved. The proof files of all three contain none. The only `sorry` lines are in the
   statement-only files of B and C, where they are deliberate.
3. **The points behave.** `recheck.py` rebuilds the explicit point sets of B and C in exact
   integer arithmetic and searches every size from 0 to 40 for collinear triples and for an
   empty convex 7-gon. Neither construction has one. `series.py` runs the same search on
   random sets to show it can find them, and `crosscheck.py` compares it with a second
   search written a different way.
4. **It rebuilds.** Each proof is compiled from source at the pinned version and Lean is
   asked which axioms the main theorems use.

## Results

| Check | A | B | C |
| --- | --- | --- | --- |
| States Horton's theorem | yes | yes | yes |
| Shortcut patterns in proof files | 0 | 0 | 0 |
| Point set recomputed, sizes 0 to 40 | no explicit point set | pass, 41 of 41 | pass, 41 of 41 |
| Rebuilt from source by us | pass, 8,934 jobs | pass, 18,264 jobs | pass, 9,048 jobs |
| Strength | read, rebuilt | read, recomputed, rebuilt | read, recomputed, rebuilt |

All three built without errors at their pinned versions. Lean reports that each of these ten
theorems depends only on `propext`, `Classical.choice` and `Quot.sound`:

- A: `Prize.Horton.horton_no_empty_seven`, `Prize.Horton.horton_no_empty_k_gon`,
  `Prize.Horton.no_finite_threshold`
- B: `Erdos216.erdos_216`, `Erdos216.cardSet_eq_empty`, `Erdos216.cardSetInterior_eq_empty`
- C: `Horton.erdos_216_ge_seven`, `Horton.horton_euclidean`, `Horton.cardSet'_eq_empty`,
  `Horton.erdos_216'`

For C we built the `Solution` target, which holds the problem 216 proof, not the rest of
that repository. The build output is in `results/rebuild.log`.

Controls for check 3: in random point sets, 40 per size, the search found an empty 7-gon in
all 40 sets at every size from 17 to 40. The second search agreed with the first on 120 of
120 random sets.

## Run it

```
python3 recheck.py controls        # the detector on known cases
python3 recheck.py star7js 0 40    # proof B's construction
python3 recheck.py helsel 0 40     # proof C's construction
python3 crosscheck.py              # second implementation
python3 series.py                  # random sets by size; writes series.json
./scan.sh <path-to-a-cloned-repo>  # shortcut patterns
```

Rebuild the three proofs:

```
# A
git clone https://github.com/tester-lean/jsp-000198-horton-lean.git a && cd a && git checkout 313363e
lake exe cache get && lake build && lake env lean Prize/Audit.lean && cd ..

# B
git clone https://github.com/star7js/erdos-lean.git b && cd b && git checkout a8bbb56
lake exe cache get && lake build
printf 'import Solution\n#print axioms Erdos216.erdos_216\n' > Audit.lean && lake env lean Audit.lean && cd ..

# C
git clone https://github.com/IamMikeHelsel/lean-erdos-proofs.git c && cd c && git checkout 7915ff4
lake exe cache get && lake build Solution
printf 'import Solution\n#print axioms Horton.erdos_216_ge_seven\n' > Audit.lean && lake env lean Audit.lean && cd ..
```

## Limits

- Recomputing 41 sizes is evidence about the constructions, not a proof for every size. The
  proof for every size is the Lean.
- Proof A chooses its constants through an existence argument, so there is no explicit point
  set to recompute.
- Check 1 is a reading. The files that state the theorems are each under 200 lines, so the
  reading is easy to repeat.
- The logs in `results/` are from our run on 26 November 2026.
