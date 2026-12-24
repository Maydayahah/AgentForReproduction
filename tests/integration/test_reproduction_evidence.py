"""Static integrity checks on the committed Project 2 evidence bundle (no LLM, no data required)."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EVIDENCE = ROOT / "artifacts" / "evidence"
OUTPUT = ROOT / "projects" / "reproduction" / "output"


def _load(name: str) -> dict:
    return json.loads((EVIDENCE / name).read_text(encoding="utf-8"))


def test_deterministic_baseline_manifest_hashes_match_committed_outputs():
    manifest = _load("p08_reproduction_manifest.json")
    report = OUTPUT / "report.docx"
    assert report.exists()
    assert hashlib.sha256(report.read_bytes()).hexdigest() == manifest["report_sha256"]
    for name, digest in manifest["figure_sha256"].items():
        fig = OUTPUT / "figures" / name
        assert fig.exists(), name
        assert hashlib.sha256(fig.read_bytes()).hexdigest() == digest, name
    assert manifest["valid_rows"] == 70303
    assert manifest["rows_1954_2014"] == 49303
    assert manifest["raw_sha256"].startswith("e905bdee")


def test_agent_run_evidence_and_independent_consistency_are_pass():
    evidence = _load("rev005_agent_reproduction_evidence.json")
    assert evidence["run_id"] == "7a184de3-2126-4995-965d-b978c7f94790"
    assert evidence["run_status"] == "PASS"
    assert evidence["evaluator"]["decision"] == "pass"

    consistency = _load("rev005_report_query_consistency.json")
    assert consistency["overall_pass"] is True
    assert consistency["run_status"] == "PASS"
    assert consistency["evaluator_decision"] == "pass"
    assert consistency["problems"] == []
    assert consistency["checks"] == {
        "run_status_PASS": True,
        "evaluator_pass": True,
        "query_artifacts_match_independent_recompute": True,
        "viz_inline_data_provenance_and_core_values": True,
        "report_claims_match_independent_recompute": True,
    }
    assert consistency["viz_artifact_checks"]["ok"] is True
