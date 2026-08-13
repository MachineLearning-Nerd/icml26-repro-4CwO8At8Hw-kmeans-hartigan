# Branch and attribution audit

## Before normalization

- Repository: `MachineLearning-Nerd/icml26-repro-4CwO8At8Hw-kmeans-hartigan`
- Branch: `master` only
- Reachable commit: `c5d6737c193af4fcb5d88a4945b683af81e47727`
- Historical author and committer: `DineshAI <dinesh@local>`
- Historical message claimed “6/6 claims VERIFIED” and included a Claude co-author trailer.
- No README or claim-to-evidence ledger was present.

## After normalization

- Canonical repository: `MachineLearning-Nerd/icml26-kmeans-hartigan`
- Canonical branch: `main`
- Branch policy: one public branch; no claim-specific branch carries separate evidence.
- Audit commits use `MachineLearning-Nerd <37579156+MachineLearning-Nerd@users.noreply.github.com>`.
- All reachable commit identities are normalized to MachineLearning-Nerd and the unwanted Claude trailer is removed.
- The old `master` branch is deleted after `main` is pushed and made default.

The authoritative claim statuses are in [outputs/verdict.json](outputs/verdict.json), not in historical commit messages.
