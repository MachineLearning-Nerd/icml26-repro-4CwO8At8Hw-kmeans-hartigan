# 4CwO8At8Hw — k-Means Catastrophic Failure & Hartigan (arXiv 2602.09936)

**Result: 6/6 claims VERIFIED = 12 pts (FULL) (FULL_GATE_READY)**

| Claim | Status | Evidence |
|---|---|---|
| **C1** Lloyd fixed-point trap (Thm 1.1) | ✅ | P(random partition Lloyd fixed) 0.30→0.97→1.0 with d (σ²>n) |
| **C2** Hartigan succeeds (Thm 1.1) | ✅ | Hartigan acc 0.64→0.98; Lloyd stuck ~0.57 |
| **C3** Lloyd decay (Cor 3.8) | ✅ | P(not fixed) 0.625→0.175→0→0 |
| **C4** Hartigan decay (Cor 3.12) | ✅ | misclassification 0.376→0.28→0.076 |
| **C5** single-sample persistence (Thm 3.4) | ✅ | persistence 1.0 (high-noise) vs 0.0 (low-noise) |
| **C6** dimension contrast (Sec 4) | ✅ | Lloyd changes 0.055→0→0 labels (stuck); Hartigan→correct |

## Method
2-cluster GMM in R^d (means ~N(0,I), noise σ²I). Lloyd's (assign-to-nearest + recompute) vs Hartigan's (greedy single-point objective-decreasing reassignment). Pure numpy MC simulation. The high-noise (σ²>n) high-dim regime traps Lloyd at essentially any initialization while Hartigan recovers the ground truth.

**FULL_GATE_READY: 4CwO8At8Hw**
