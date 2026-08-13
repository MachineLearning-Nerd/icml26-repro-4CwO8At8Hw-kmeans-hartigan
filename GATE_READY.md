# Publication gate — k-Means Failure and Hartigan's Algorithm

**Package status:** ready for publication as a conservative finite clean-room evidence audit

- Selected finite checks: **6/6 pass**
- Claim groups with finite proxies: **6/6**
- Paper-level claims independently verified: **0/6**
- Overall reproduction status: **INCONCLUSIVE**
- `publication_gate_passed`: **true**
- `tests_passed`: **true** for the selected finite checks
- Full paper reproduction: **false**

A gate `PASS` means that the selected finite checks passed and the claim ledger is internally consistent. It does not mean that the paper's theorem statements, official experiments, or real-world datasets have been reproduced.

Authoritative records:

- [outputs/verdict.json](outputs/verdict.json)
- [publication_gate.json](publication_gate.json)

Re-run:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 repro/src/verify_ledger.py
PYTHONDONTWRITEBYTECODE=1 python3 repro/src/finalize_gate.py
```
