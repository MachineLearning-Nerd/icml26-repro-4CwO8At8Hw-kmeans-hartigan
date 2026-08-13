# Claim 6 — Dimension contrast

**Paper anchor:** Section 4 synthetic results.

**Status:** `FINITE_DIMENSION_CONTRAST_PROXY` — pass; `paper_claim_verified: false`.

## Production path

For 20 seeded trials at `d={50,200,1000}`, the audit measures the fraction of labels changed by Lloyd from the initial partition and the Hartigan best-permutation accuracy. The local predicate requires Lloyd to become more inert and Hartigan accuracy to improve.

## Result

Lloyd label-change fractions are `0.055`, `0.000`, and `0.000`; Hartigan accuracies are `0.650`, `0.735`, and `0.920`. The paper's official NMI comparisons, alternative baselines, and real-world datasets remain unreproduced.

Evidence: [`outputs/verdict.json`](../../../outputs/verdict.json), claim `c6_dimension_contrast`.
