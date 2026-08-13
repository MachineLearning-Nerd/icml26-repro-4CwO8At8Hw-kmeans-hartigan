# Claim 1 — Lloyd fixed-point proliferation

**Paper anchor:** Theorem 1.1.

**Status:** `FINITE_LLOYD_FIXED_POINT_PROXY` — pass; `paper_claim_verified: false`.

## Production path

`sample_gmm` generates the two-cluster Gaussian model. For `d={50,200,1000}`, 60 seeded trials draw a filtered approximately balanced random partition and call `is_lloyd_fixed_point`, which computes centroids and checks whether one nearest-centroid update changes no labels.

## Result

The fixed fractions are `0.300`, `0.967`, and `1.000`. This finite trend supports the selected diagnostic only; it does not enumerate all approximately balanced partitions or establish the theorem's probability bound.

Evidence: [`outputs/verdict.json`](../../../outputs/verdict.json), claim `c1_lloyd_fixed_point`.
