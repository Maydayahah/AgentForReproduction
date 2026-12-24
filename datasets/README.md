# SciSciNet v1 dataset — Project 2 real data (documented byte-range sample)

All empirical analysis in this repository uses **real** public data: a deterministic byte-range sample of the **SciSciNet v1** `SciSciNet_Papers.tsv` (Wu, Wang & Evans, Nature 2019 precomputed-metric dataset, Northwestern-CSSI/sciscinet-v1 on Hugging Face). Raw and derived files are kept under `datasets/raw/` and `datasets/derived/` (gitignored); curated manifests are tracked under `artifacts/evidence/`; full provenance is in `docs/DATA_PROVENANCE.md`. Synthetic data is used only in unit tests, never as evidence.

## Fetch script

| Script | Purpose | Command |
|---|---|---|
| `scripts/fetch_sciscinet_subset.py` | Fetch a `SciSciNet_Papers.tsv` **deterministic byte-range sample** (default 24 × 1 MiB ranges, complete lines only, keeps rows with `Disruption`, `Team_Size > 0`, `Year`, `Citation_Count`) and materialize the `papers` parquet (70,303 rows, 1876–2022) | `.venv/bin/python datasets/scripts/fetch_sciscinet_subset.py --chunks 24 --chunk-bytes 1048576` |

The full TSV is ~17.6 GB and is **not** downloaded; the script performs HTTP Range requests against the public URL recorded in the script and checks the SHA256 of the concatenated raw sample (`e905bdee…`).

## Scope metadata (`metadata/sciscinet.json`)

Marks `papers` as a deterministic byte-range sample with precomputed `Disruption` (not a uniform random sample; disruption is not recomputed from citation neighborhoods). `dataset.inspect_schema` attaches these notes and the harness forwards them to the planner, role agents and evaluator.

## Key facts

- **SciSciNet v1 sample:** 70,303 papers, 1876–2022 (49,303 in 1954–2014), 24 × 1 MiB byte ranges from the 17.6 GB TSV; `Team_Size` 1–2935 (median 3); small m≤3: 39,317, large m>3: 30,986; `Disruption` precomputed; missing DOI 2,776, DocType 4,614, Institution_Count 16,136, C5 14,064, C10 29,332; 5 rows share the malformed DOI `10.3324/%X`; `PaperID` unique.
- Provenance, filters, gaps and bias notes: `docs/DATA_PROVENANCE.md`; manifests: `artifacts/evidence/p01_sciscinet_manifest.json`, `artifacts/evidence/p08_reproduction_manifest.json`.
