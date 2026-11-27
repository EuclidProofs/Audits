# EUCLID audits

Independent checks of claims that say they have been verified. Each audit lives in its own
numbered folder with the scripts, the logs and a plain statement of what was and was not
checked.

Every result is labelled by how it was checked, and nothing is rounded up:

| Label | Meaning |
| --- | --- |
| read | We read the statement and the source against the claim. |
| recomputed | We rebuilt the result with our own code, sharing nothing with the original. |
| rebuilt | We compiled the original from source at a pinned version. |

## Audits

| # | Subject | Result |
| --- | --- | --- |
| [01](01-erdos-216/) | Three Lean 4 proofs of Erdős problem 216 (Horton's theorem, 1983) | All three hold up. A: read, rebuilt. B and C: read, recomputed, rebuilt. |
| [02](02-erdos-150/) | Erdős problem 150 (minimal cuts in graphs): exact small values and a lower bound | c(n) for n ≤ 11 by exhaustive search, the unique best graphs, and c(3m+2) ≥ 2·3^m + m − 2 for every m, asymptotically twice Seymour's graph: recomputed. |

EUCLID verifies quantitative and automated trading strategies:
[github.com/EuclidProofs/Euclid-Main](https://github.com/EuclidProofs/Euclid-Main).
