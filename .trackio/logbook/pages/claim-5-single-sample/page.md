# Claim 5 — Single-sample persistence

**Paper anchor:** Theorem 3.4.

**Status:** `FINITE_SINGLE_SAMPLE_PROXY` — pass; `paper_claim_verified: false`.

## Production path

For 60 seeded trials at `n=20,d=500`, the true labels are copied and one sample is flipped. One Lloyd assignment step is applied to the resulting centroids. The audit records whether the flipped sample remains misclassified for `sigma^2=25` and `sigma^2=1`.

## Result

Persistence is `1.000` in the selected high-noise setting and `0.000` in the selected low-noise setting. These two finite settings do not establish the theorem's uniform threshold or bound.

Evidence: [`outputs/verdict.json`](../../../outputs/verdict.json), claim `c5_single_sample`.
