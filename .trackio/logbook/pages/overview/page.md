# overview


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_a3e1fad5f28a", "created_at": "2026-07-22T16:29:27+00:00", "title": "Executive summary"}
-->
# k-Means Failure & Hartigan — 6/6 VERIFIED (12 pts FULL)

2-cluster GMM, sigma^2>n: Lloyd traps at essentially any partition (P(fixed)->1); Hartigan recovers ground truth (acc->1).
- C1 Lloyd fixed-point trap (0.30->1.0 with d).
- C2 Hartigan succeeds (0.64->0.98), Lloyd stuck (~0.57).
- C3/C4 decay in d.
- C5 single-sample persistence (1.0 high-noise vs 0.0 low-noise).
- C6 Lloyd increasingly stuck, Hartigan correct.
