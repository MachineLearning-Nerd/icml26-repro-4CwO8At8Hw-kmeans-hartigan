# Claim 4 — Hartigan error decay

**Paper anchor:** Corollary 3.12.

**Status:** `FINITE_HARTIGAN_DECAY_PROXY` — pass; `paper_claim_verified: false`.

## Production path

For `d={50,200,1000}`, 25 seeded trials run Hartigan from random initial labels and measure best-permutation misclassification against the generated labels.

## Result

Misclassification is `0.376`, `0.280`, and `0.076`. The finite trend does not enumerate all initial partitions or prove the corollary's high-probability statement.

Evidence: [`outputs/verdict.json`](../../../outputs/verdict.json), claim `c4_hartigan_decay`.
