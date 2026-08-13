# Verification run

Run from the repository root:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 repro/src/verify_ledger.py > outputs/verify_run.log
PYTHONDONTWRITEBYTECODE=1 python3 repro/src/finalize_gate.py
```

The canonical run produced:

```text
Finite proxies: 6/6; paper claims: 0/6; overall: INCONCLUSIVE
Publication gate: PASS; finite proxies 6/6; paper claims 0/6; overall INCONCLUSIVE
```

The gate checks the six claim keys, requires every `paper_claim_verified` value to remain false, checks summary counts, and records `full_paper_reproduction: false`.

Authoritative files:

- [`outputs/verdict.json`](../../../outputs/verdict.json)
- [`outputs/gate.json`](../../../outputs/gate.json)
- [`publication_gate.json`](../../../publication_gate.json)
