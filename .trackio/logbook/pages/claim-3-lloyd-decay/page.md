# Claim 3 — Lloyd non-fixed decay

**Paper anchor:** Corollary 3.8.

**Status:** `FINITE_LLOYD_DECAY_PROXY` — pass; `paper_claim_verified: false`.

## Production path

For `d={50,100,200,500,1000}`, 80 seeded trials estimate whether each filtered random partition is not fixed by one Lloyd update. The local predicate accepts a decreasing trend with a sufficiently smaller final value.

## Result

The estimated non-fixed fractions are `0.625`, `0.175`, `0.000`, `0.000`, and `0.000`. This does not establish the paper's exponential envelope or its all-partitions union bound.

Evidence: [`outputs/verdict.json`](../../../outputs/verdict.json), claim `c3_lloyd_decay`.
