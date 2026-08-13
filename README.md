# ICML 2026 — k-Means Failure and Hartigan's Algorithm

Independent finite-proxy evidence audit for [The Catastrophic Failure of the k-Means Algorithm in High Dimensions, and How Hartigan's Algorithm Avoids It](https://arxiv.org/abs/2602.09936) by Roy R. Lederman, David Silva-Sánchez, Ziling Chen, Gilles Mordant, Amnon Balanov, and Tamir Bendory.

This is the normalized repository for the former `icml26-repro-4CwO8At8Hw-kmeans-hartigan`. The canonical repository is `MachineLearning-Nerd/icml26-kmeans-hartigan`, with one canonical branch: `main`.

## Result

**Overall status: INCONCLUSIVE**

- 6/6 selected finite clean-room proxies pass.
- 0/6 paper-level claims are independently verified.
- The audit reproduces a small two-cluster Gaussian-mixture diagnostic using NumPy, Lloyd updates, and Hartigan single-point moves.
- The paper's theorem proofs, official numerical comparison pipeline, and real-world datasets are not reproduced.

A finite proxy passing is evidence about the selected model, seeds, dimensions, and thresholds. It is not a theorem proof, an asymptotic guarantee, or an official implementation.

## Paper

The paper studies a two-component isotropic Gaussian mixture in a high-noise, high-dimensional regime. It proves that essentially every approximately balanced partition can become a fixed point of Lloyd's algorithm, while Hartigan's greedy single-sample updates avoid incorrect fixed points with high probability. The paper also reports synthetic comparisons and experiments on Olivetti faces and three 20 Newsgroups-derived datasets.

The bundled audit covers only a clean-room finite diagnostic with `K=2`, random Gaussian centers, isotropic noise, selected dimensions, and fixed random seeds. It does not validate the theorem bounds, enumerate all partitions, reproduce the paper's alternative baselines, or reproduce the real-data results.

- Authors: Roy R. Lederman, David Silva-Sánchez, Ziling Chen, Gilles Mordant, Amnon Balanov, and Tamir Bendory
- arXiv: [2602.09936](https://arxiv.org/abs/2602.09936)
- OpenReview: [4CwO8At8Hw](https://openreview.net/forum?id=4CwO8At8Hw)
- Paper snapshot: [`docs/paper.txt`](docs/paper.txt) and [`docs/paper.html`](docs/paper.html)
- Paper license: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

## Repository contents

| Path | Role |
| --- | --- |
| `repro/src/core.py` | Clean-room two-cluster GMM, Lloyd, Hartigan, and clustering-accuracy primitives. |
| `repro/src/verify.py` | Raw seeded finite checks; writes `outputs/raw_claims.json`. |
| `repro/src/verify_ledger.py` | Conservative six-claim ledger; writes `outputs/verdict.json`. |
| `repro/src/finalize_gate.py` | Validates ledger invariants and writes the publication gate. |
| `outputs/raw_claims.json` | Raw finite measurements and pass/fail checks. |
| `outputs/verdict.json` | Authoritative statuses, evidence, and limitations. |
| `outputs/verify_run.log` | Canonical verification output. |
| `publication_gate.json` | Generated package-consistency gate. |
| `.trackio/` | Claim-to-evidence logbook and per-claim pages. |

## Claim-to-evidence ledger

| Claim | Paper reference | How evidence is produced | Status |
| --- | --- | --- | --- |
| C1 — Lloyd fixed-point proliferation | Theorem 1.1 | 60 seeded GMM trials at `d={50,200,1000}` estimate the fraction of filtered balanced random partitions fixed by one Lloyd update. | `FINITE_LLOYD_FIXED_POINT_PROXY` — pass |
| C2 — Hartigan recovery contrast | Theorem 1.1 | 20 seeded trials per dimension compare best-permutation accuracy after clean-room Hartigan and Lloyd runs. | `FINITE_HARTIGAN_RECOVERY_PROXY` — pass |
| C3 — Lloyd non-fixed decay | Corollary 3.8 | 80 seeded trials at five dimensions estimate the finite trend of non-fixed Lloyd partitions. | `FINITE_LLOYD_DECAY_PROXY` — pass |
| C4 — Hartigan error decay | Corollary 3.12 | 25 seeded trials at three dimensions measure Hartigan misclassification after convergence. | `FINITE_HARTIGAN_DECAY_PROXY` — pass |
| C5 — single-sample persistence | Theorem 3.4 | 60 seeded one-label-flip trials compare one-step persistence in high- and low-noise settings. | `FINITE_SINGLE_SAMPLE_PROXY` — pass |
| C6 — dimension contrast | Section 4 synthetic results | 20 seeded trials per dimension measure Lloyd label changes and Hartigan accuracy. | `FINITE_DIMENSION_CONTRAST_PROXY` — pass |

Every row has `paper_claim_verified: false` in [`outputs/verdict.json`](outputs/verdict.json). The official NMI, PCA, SDP, spectral, Olivetti, and 20 Newsgroups experiments remain out of scope for this finite audit.

## Evidence production path

```text
repro/src/core.py
        |
        v
repro/src/verify.py          -- raw NumPy finite computations
        |
        v
outputs/raw_claims.json
        |
        v
repro/src/verify_ledger.py   -- conservative six-claim ledger
        |
        v
outputs/verdict.json
        |
        v
repro/src/finalize_gate.py
        +--> outputs/gate.json
        +--> publication_gate.json
```

Run from the repository root:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 repro/src/verify_ledger.py
PYTHONDONTWRITEBYTECODE=1 python3 repro/src/finalize_gate.py
python3 -m json.tool outputs/verdict.json
python3 -m json.tool publication_gate.json
```

Expected summary:

```text
Finite proxies: 6/6; paper claims: 0/6; overall: INCONCLUSIVE
Publication gate: PASS; finite proxies 6/6; paper claims 0/6; overall INCONCLUSIVE
```

The gate `PASS` means that the selected finite checks passed and the package is internally consistent. It does not mean that the paper's theorem statements, official experiments, or real-world datasets have been reproduced.

## Branch policy

The historical repository had one public `master` branch and one legacy audit commit. The normalized repository has one public `main` branch. There are no claim-specific branches: all evidence is recorded in the canonical ledger and Trackio logbook. See [BRANCH_AUDIT.md](BRANCH_AUDIT.md).

## Citation

```bibtex
@article{lederman2026catastrophic,
  title={The Catastrophic Failure of the k-Means Algorithm in High Dimensions, and How Hartigan's Algorithm Avoids It},
  author={Lederman, Roy R. and Silva-S{\'a}nchez, David and Chen, Ziling and Mordant, Gilles and Balanov, Amnon and Bendory, Tamir},
  journal={arXiv preprint arXiv:2602.09936},
  year={2026},
  url={https://arxiv.org/abs/2602.09936}
}
```

## Thank you

Thank you to Roy R. Lederman, David Silva-Sánchez, Ziling Chen, Gilles Mordant, Amnon Balanov, and Tamir Bendory for making this work available for study and reproduction. This repository is an independent educational evidence audit, not an official implementation, endorsement, or claim of authorship by the paper authors.

## Attribution

The repository-level audit code and documentation are maintained by MachineLearning-Nerd. The paper, its text, figures, terminology, and scientific claims remain the authors' work. Consult the paper for its applicable license.
