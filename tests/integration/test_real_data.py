"""Real-data integrity check for the SciSciNet v1 byte-range sample (not synthetic)."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]


def test_sciscinet_real_subset_integrity():
    manifest_path = ROOT / "artifacts" / "evidence" / "p01_sciscinet_manifest.json"
    assert manifest_path.exists(), "SciSciNet fetch has not been run (see datasets/README.md)"
    m = json.loads(manifest_path.read_text(encoding="utf-8"))
    raw_path = ROOT / m["raw_file"]
    parquet_path = ROOT / m["parquet_file"]
    assert raw_path.exists() and parquet_path.exists()
    assert hashlib.sha256(raw_path.read_bytes()).hexdigest() == m["raw_sha256"]
    df = pd.read_parquet(parquet_path)
    assert len(df) > 0 and len(df) == m["valid_rows"]
    assert {"Disruption", "Team_Size", "Citation_Count", "Year"}.issubset(df.columns)
    assert df["Disruption"].notna().all() and df["Team_Size"].notna().all()
    assert (df["Team_Size"] > 0).all()
