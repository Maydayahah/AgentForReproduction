# SciFlow Project 2 — Agent-driven Scientific Reproduction (Wu, Wang & Evans, Nature 2019)

**Standalone repository for Project 2** (independent runnable extraction of `projects/reproduction/` with the shared SciFlow core vendored). **Upstream monorepo / Project 1:** <https://github.com/Maydayahah/AgentForScience> (commit `05eea80`, 2026-12-25).

This repository contains an **Agent-driven partial independent replication** of *"Large teams develop and small teams disrupt science and technology"* (Wu, Wang & Evans, Nature 566, 378–382, 2019) on a real **SciSciNet v1** byte-range sample (70,303 papers, 1876–2022), built on the same shared harness used for Project 1:

- **Primary path (Agent-driven):** LLM Planner builds a dynamic plan → role agents inspect the schema, generate read-only SQL, publish an interactive visualization → Evaluator judges → Reporter writes the report. Final real-LLM run `7a184de3-2126-4995-965d-b978c7f94790` (DeepSeek `deepseek-flash`, `planner-v6` / `roles-v9`) is **PASS / evaluator pass**; independent pandas/scipy recomputation in `artifacts/evidence/rev005_report_query_consistency.json` reports `overall_pass=true` (104/104 inline visualization numbers traceable, 9/9 required claims matched, 0 causal-language hits).
- **Deterministic baseline (separately labeled):** fixed-SQL CLI `projects/reproduction/cli/reproduce.py` producing `projects/reproduction/output/report.docx` + 2 figures + `artifacts/evidence/p08_reproduction_manifest.json`. It is **not** the Agent run and does not reuse Agent numbers; the recorded `harness_status: PARTIAL` in that manifest belongs to an old pre-fix P08 run (`ed3f6cc3…`), not the final Agent PASS.

> Status is **agent verification**, not human approval. Human review gates R0–R4 / REV-* remain `HUMAN_REVIEW_PENDING`. This is a **partial independent replication** (descriptive/correlational), not an exact reproduction: SciSciNet `Disruption` is precomputed (not recomputed from citation neighborhoods), the byte-range sample is deterministic and not a uniform random sample, no causal claim is made.

## Repository layout

```text
core/                         Shared SciFlow harness core, vendored from AgentForScience commit 05eea80
                              (agent provider, typed state + dynamic DAG planner, role agents, bounded tools,
                               read-only SQL guard + DuckDB lockdown, artifact store, event ledger)
projects/reproduction/        Project 2 code, prompt, deterministic CLI report + figures, README
datasets/                     SciSciNet v1 fetch script + scope metadata (raw/derived data are gitignored)
scripts/                      rev005 Agent reproduction + consistency checker + WebKit probes
tests/                        unit tests (shared core) + real-data + evidence integrity tests
artifacts/evidence/           sanitized evidence bundle (P01 manifest, P08 manifest, REV-005 runs, audit)
docs/                         reports, provenance, architecture figure, security audit, demo video + stills
```

Project 1 (conversational web UI, OpenAlex ECNU data, three visualization classes) is **not** part of this repo; see the upstream monorepo.

## Quick start

```bash
python3 -m venv .venv
.venv/bin/pip install -e ".[dev]"

# Real SciSciNet v1 byte-range sample: 24 x 1 MiB HTTP ranges, complete lines only -> 70,303 papers
.venv/bin/python datasets/scripts/fetch_sciscinet_subset.py --chunks 24 --chunk-bytes 1048576

# Deterministic baseline (no LLM key needed; writes report.docx + figures + p08 manifest)
.venv/bin/python projects/reproduction/cli/reproduce.py

# Agent-driven reproduction (needs a real OpenAI-compatible LLM key in .env)
cp .env.example .env    # fill SCIFLOW_LLM_API_KEY (+ optional base URL / model)
.venv/bin/python scripts/rev005_agent_reproduction.py
.venv/bin/python scripts/rev005_report_consistency.py --out artifacts/evidence/rev005_report_query_consistency.json

# Tests
.venv/bin/python -m pytest tests
```

Without `SCIFLOW_LLM_API_KEY`, the Agent script reports `BLOCKED_LLM_CREDENTIALS` and never fabricates an LLM result; the deterministic baseline still runs normally.

## Verified results (run `7a184de3…`, PASS / evaluator pass; independent recomputation)

| Metric (all 70,303 papers; n=49,303 in 1954–2014) | Small teams (m ≤ 3) | Large teams (m > 3) | Difference |
|---|---:|---:|---:|
| n papers | 39,317 | 30,986 | — |
| Mean Disruption | 0.00407 | −0.00075 | +0.00482 |
| Mean Citation_Count | 26.51 | 30.73 | −4.22 |
| Mean observation-level Disruption percentile | 0.521 | 0.469 | — |
| Mean observation-level Citation percentile | 0.450 | 0.518 | — |

- Tie-corrected **Spearman** ρ(Team_Size, Disruption) = **−0.120**, ρ(Team_Size, Citation_Count) = **+0.144** (n = 70,303); C5 ρ = +0.327, C10 ρ = +0.305.
- Window robustness: W=5 −0.136/+0.202; W=10 −0.138/+0.213; W=20 −0.111/+0.199; W=40 −0.078/+0.134.
- Evidence: 6-step LLM plan, 9 LLM calls, 3 query artifacts (`944df7a3…` 20 rows, `e63b6494…` 28 rows, `033dfd47…` 16 rows), interactive 4-panel visualization `c046cc25…` (300,429 B, hash verified), WebKit `interaction_pass=true`; full details in `docs/REV005_SCISCINET_AGENT_REPRODUCTION.md`, `docs/PAPER_REPRODUCTION.md`.
- Deterministic baseline (10,000-row deterministic sample): Spearman −0.1296 (disruption) / +0.2183 (citations); Welch p=0.00615; Kruskal–Wallis H=184.85; report/figure hashes match `artifacts/evidence/p08_reproduction_manifest.json`.

## Verification performed for this standalone repository (2026-12-25)

In a clean copy (no pre-existing `.venv`, runtime dir, or datasets), the following were executed successfully:

- `.venv/bin/pip install -e ".[dev]"` → exit 0.
- `.venv/bin/python datasets/scripts/fetch_sciscinet_subset.py --chunks 24 --chunk-bytes 1048576` → exit 0, `valid_rows: 70303`, `raw_sha256: e905bdee09b28c5c1d2e95f1c5e8301bc2fe2ec23920ed8e52b3385c8f464f48` (matches the committed manifest).
- `.venv/bin/python -m pytest tests` → **16 passed, 13 skipped** (the 13 skips are shared-core unit tests that require the Project 1 ECNU/OpenAlex dataset, auto-skipped by `tests/unit/conftest.py` when `datasets/derived/ecnu_subset.duckdb` is absent).
- `.venv/bin/python projects/reproduction/cli/reproduce.py` → exit 0 with `harness_status: BLOCKED_LLM_CREDENTIALS` (no `.env` in the fresh copy); deterministic statistics and binned table equal to the committed manifest.

## Outputs and evidence

- `docs/PAPER_REPRODUCTION.md` — consolidated reproduction report (methods, results, comparison with the original paper, limitations)
- `docs/REV005_SCISCINET_AGENT_REPRODUCTION.md` — final Agent-driven run report + rejected-run history + data-quality audit
- `artifacts/evidence/rev005_agent_reproduction_evidence.json` — full sanitized evidence for run `7a184de3…` (plus earlier `run1..run7` / consistency-failure evidence retained)
- `artifacts/evidence/rev005_report_query_consistency.json` — independent pandas/scipy recomputation (`overall_pass=true`)
- `artifacts/evidence/rev005_repro_viz_v4_interaction.json/.png` — WebKit interaction evidence for the Agent visualization
- `projects/reproduction/output/report.docx`, `projects/reproduction/output/figures/fig1_team_size_disruption_citations.png`, `fig2_window_sensitivity.png` — deterministic baseline report + figures
- `artifacts/evidence/p08_reproduction_manifest.json`, `artifacts/evidence/p01_sciscinet_manifest.json` — baseline run manifest and data-fetch manifest
- `docs/design/project2_reproduction.{svg,png,pdf}` — Design Test Option A figure (180 × 150 mm; standalone legend in `docs/design/FIGURE_LEGENDS.md`)
- `docs/demo/project2_demo.mp4` — Project 2 demo video (3:00.4, 18,255,728 B, 1280×720 @ 10 fps, H.264 + AAC, synthetic English TTS narration + burned-in captions; <https://github.com/Maydayahah/AgentForReproduction/blob/main/docs/demo/project2_demo.mp4>); 6 stills in `docs/demo/frames/project2_*.png`

## Scope and limitations (not hidden)

- **Partial independent replication**, secondary analysis of precomputed SciSciNet v1 metrics: `Disruption` is precomputed on the full MAG-derived citation graph and not recomputed here; the byte-range sample is deterministic, not uniform random; no author/topic/journal fixed effects; no causal claims. Original study used >65M Web of Science papers/patents/software; this sample has 70,303 papers (49,303 in 1954–2014).
- Data quality: 5 rows share malformed DOI `10.3324/%X`; missing values DOI 2,776, DocType 4,614, Institution_Count 16,136, C5 14,064, C10 29,332; `PaperID` unique.
- `BLOCKER-SANDBOX`: no verified isolated runtime; arbitrary generated code execution (`code.execute_untrusted`) is fail-closed `SANDBOX_UNAVAILABLE`. Read-only SQL guard + DuckDB connection lockdown and sandboxed visualization iframe are defense-in-depth, not a formal sandbox.
- `scripts/rev005_report_consistency.py` re-reads the original run's runtime artifact store (`.sciflow/runtime/artifacts/7a184de3…`, gitignored and not shipped); the tracked consistency JSON is the recorded verification output. Re-running `reproduce.py` rewrites the baseline report/manifest with a new run ID and timestamp (identical statistics).
- **Standalone packaging of the shared core:** `core/` is a vendored copy pinned to AgentForScience commit `05eea80b2a9dca92bb7e05a0790c6c558eb13a7` (2026-12-25); development history and Project 1 materials live in the upstream monorepo. Some inherited docs (`docs/DATA_PROVENANCE.md`, `docs/REV006_CODE_SECURITY_AUDIT.md`, `docs/DECISIONS.md`) mention Project 1/OpenAlex artifacts that are not included in this repository; Project 2 evidence is self-contained.
- Demo video is committed at `docs/demo/project2_demo.mp4` (<https://github.com/Maydayahah/AgentForReproduction/blob/main/docs/demo/project2_demo.mp4>); stills are in `docs/demo/frames/`. Human review gates remain `HUMAN_REVIEW_PENDING`.
