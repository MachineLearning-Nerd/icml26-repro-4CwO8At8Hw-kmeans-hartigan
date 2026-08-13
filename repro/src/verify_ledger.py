"""Build the conservative six-claim ledger for arXiv 2602.09936."""
from __future__ import annotations

import json
import runpy
from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "repro" / "src"
OUT = ROOT / "outputs"
OUT.mkdir(parents=True, exist_ok=True)

runpy.run_path(str(SRC / "verify.py"), run_name="__main__")
raw = json.loads((OUT / "raw_claims.json").read_text(encoding="utf-8"))


def proxy(key: str, title: str, reference: str, status: str, limitations: list[str]) -> dict:
    item = raw["claims"][key]
    return {
        "title": title,
        "paper_reference": reference,
        "status": status,
        "finite_proxy_attempted": True,
        "finite_proxy_passed": item.get("FINITE_CHECK") == "PASS",
        "paper_claim_verified": False,
        "evidence": item,
        "limitations": limitations,
    }


claims = {
    "c1_lloyd_fixed_point": proxy(
        "C1_lloyd_fixed_point_pathology",
        "Finite Lloyd fixed-point-proliferation proxy",
        "Theorem 1.1 and the paper's high-noise Lloyd fixed-point result",
        "FINITE_LLOYD_FIXED_POINT_PROXY",
        [
            "Sixty seeded trials at three dimensions estimate the fraction of filtered balanced partitions fixed by one Lloyd update.",
            "This does not prove the event over all approximately balanced partitions or its asymptotic bound.",
        ],
    ),
    "c2_hartigan_recovery": proxy(
        "C2_hartigan_succeeds",
        "Finite Hartigan-versus-Lloyd recovery proxy",
        "Theorem 1.1 and the claim that Hartigan avoids Lloyd's pathology",
        "FINITE_HARTIGAN_RECOVERY_PROXY",
        [
            "Twenty seeded two-cluster trials at each of three dimensions compare accuracy after clean-room Lloyd and Hartigan runs.",
            "Finite accuracy is not a proof that no incorrect Hartigan fixed point exists with high probability.",
        ],
    ),
    "c3_lloyd_decay": proxy(
        "C3_lloyd_decay",
        "Finite Lloyd non-fixed decay proxy",
        "Corollary 3.8 and its d-dependent non-fixed-point bound",
        "FINITE_LLOYD_DECAY_PROXY",
        [
            "Eighty seeded trials at five dimensions estimate the trend of the probability that a filtered partition is not Lloyd-fixed.",
            "A finite monotone trend does not establish the stated exponential bound or the theorem's union over partitions.",
        ],
    ),
    "c4_hartigan_decay": proxy(
        "C4_hartigan_decay",
        "Finite Hartigan error-decay proxy",
        "Corollary 3.12 and the absence of incorrect Hartigan fixed points in the asymptotic regime",
        "FINITE_HARTIGAN_DECAY_PROXY",
        [
            "Twenty-five seeded trials at three dimensions estimate Hartigan misclassification after convergence.",
            "The audit does not enumerate all partitions or prove the corollary's high-probability statement.",
        ],
    ),
    "c5_single_sample": proxy(
        "C5_single_sample_persistence",
        "Finite single-sample persistence proxy",
        "Theorem 3.4 on one misclassified sample under a high-noise Lloyd update",
        "FINITE_SINGLE_SAMPLE_PROXY",
        [
            "Sixty seeded trials compare one-step persistence after a single label flip in high- and low-noise settings.",
            "The two selected noise values and one dimension are an illustrative finite diagnostic, not the theorem's uniform bound.",
        ],
    ),
    "c6_dimension_contrast": proxy(
        "C6_dimension_contrast",
        "Finite synthetic dimension-contrast proxy",
        "Section 4 synthetic results comparing Lloyd and Hartigan as dimension grows",
        "FINITE_DIMENSION_CONTRAST_PROXY",
        [
            "Twenty seeded trials at three dimensions measure Lloyd label changes and Hartigan accuracy.",
            "The paper's official NMI comparisons, k-means++, PCA, SDP, spectral clustering, and four real-world datasets are not reproduced.",
        ],
    ),
}

finite_passed = sum(bool(item["finite_proxy_passed"]) for item in claims.values())
verdict = {
    "schema_version": 2,
    "paper": {
        "title": "The Catastrophic Failure of the k-Means Algorithm in High Dimensions, and How Hartigan's Algorithm Avoids It",
        "authors": [
            "Roy R. Lederman",
            "David Silva-Sánchez",
            "Ziling Chen",
            "Gilles Mordant",
            "Amnon Balanov",
            "Tamir Bendory",
        ],
        "arxiv": "https://arxiv.org/abs/2602.09936",
        "openreview": "https://openreview.net/forum?id=4CwO8At8Hw",
    },
    "scope": "finite_clean_room_two_cluster_gmm_proxy_audit",
    "generated_on": date.today().isoformat(),
    "source_references": {
        "paper_snapshot": "docs/paper.txt",
        "paper_html_snapshot": "docs/paper.html",
        "paper_experimental_code_link": "Official experiment code and real-data pipeline are not bundled in this clone",
        "code_bundled": False,
    },
    "claims": claims,
    "summary": {
        "finite_proxies_passed": finite_passed,
        "finite_proxies_total": len(claims),
        "paper_claims_verified": 0,
        "paper_claims_total": len(claims),
        "overall": "INCONCLUSIVE",
    },
}
(OUT / "verdict.json").write_text(json.dumps(verdict, indent=2) + "\n", encoding="utf-8")
print(
    f"Finite proxies: {finite_passed}/{len(claims)}; paper claims: 0/{len(claims)}; "
    "overall: INCONCLUSIVE"
)
