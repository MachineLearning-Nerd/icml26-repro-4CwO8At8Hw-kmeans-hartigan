# Claims

Each row is an evidence group, not a paper-level verification. The canonical machine-readable ledger is [`outputs/verdict.json`](../../../outputs/verdict.json).

| ID | Paper anchor | Finite proxy | Status | Paper claim verified |
| --- | --- | --- | --- | --- |
| C1 | Theorem 1.1 | Lloyd fixed-point fraction rises with dimension. | `FINITE_LLOYD_FIXED_POINT_PROXY` — pass | No |
| C2 | Theorem 1.1 | Hartigan accuracy exceeds Lloyd at high dimension. | `FINITE_HARTIGAN_RECOVERY_PROXY` — pass | No |
| C3 | Corollary 3.8 | Non-fixed Lloyd fraction decays with dimension. | `FINITE_LLOYD_DECAY_PROXY` — pass | No |
| C4 | Corollary 3.12 | Hartigan misclassification decays with dimension. | `FINITE_HARTIGAN_DECAY_PROXY` — pass | No |
| C5 | Theorem 3.4 | One flipped sample persists more in high noise. | `FINITE_SINGLE_SAMPLE_PROXY` — pass | No |
| C6 | Section 4 | Lloyd becomes stuck while Hartigan remains accurate. | `FINITE_DIMENSION_CONTRAST_PROXY` — pass | No |

The word `pass` means only that the selected finite diagnostic satisfied its local predicate. It does not transfer the result to the theorem's quantifiers, asymptotics, or official experiments.

Detailed pages: [C1](#/claim-1-lloyd-fixed-point), [C2](#/claim-2-hartigan-recovery), [C3](#/claim-3-lloyd-decay), [C4](#/claim-4-hartigan-decay), [C5](#/claim-5-single-sample), and [C6](#/claim-6-dimension-contrast).
