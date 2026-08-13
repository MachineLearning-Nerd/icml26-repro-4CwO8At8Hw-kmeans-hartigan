# Claim 2 — Hartigan recovery contrast

**Paper anchor:** Theorem 1.1.

**Status:** `FINITE_HARTIGAN_RECOVERY_PROXY` — pass; `paper_claim_verified: false`.

## Production path

For 20 seeded trials at each of `d={50,200,1000}`, the same GMM generator creates a random initialization. `hartigan` performs objective-decreasing single-point moves and `lloyd` performs batch nearest-centroid updates. `clustering_accuracy` scores each result after the best label permutation.

## Result

Hartigan accuracy is `0.640`, `0.690`, `0.982`; Lloyd accuracy is `0.618`, `0.563`, `0.573`. These are finite comparisons, not evidence that no incorrect Hartigan fixed point exists with high probability.

Evidence: [`outputs/verdict.json`](../../../outputs/verdict.json), claim `c2_hartigan_recovery`.
