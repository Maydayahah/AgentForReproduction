"""Standalone Project 2 test configuration.

The vendored shared core also supports the Project 1 ECNU / OpenAlex dataset scope and the
explorer web UI. This repository ships only the SciSciNet data for Project 2, so unit tests
that exercise the ECNU scope are skipped when the ECNU derived dataset is not present.
All SciSciNet / Project 2 tests, and the shared-core tests that need no dataset, still run.
"""

from __future__ import annotations

from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
ECNU_DATA = ROOT / "datasets" / "derived" / "ecnu_subset.duckdb"

# Unit tests in tests/unit/test_harness.py that query the Project 1 ECNU (`works`) dataset scope.
ECNU_SCOPED_TESTS = {
    "test_blocked_real_llm_state_is_explicit",
    "test_duplicate_failed_sql_is_skipped_and_audited",
    "test_dynamic_mock_harness_real_sql_and_visualization",
    "test_failed_dependency_blocks_downstream_but_independent_step_runs",
    "test_graph_node_truncation_dropping_edges_is_rejected",
    "test_graph_reuse_source_preserves_nodes_edges_and_builds_group_hierarchy",
    "test_hierarchy_sql_keeps_ancestors_and_dangling_parents_are_rejected",
    "test_readonly_sql_and_connection_block_external_file_access",
    "test_revision_on_tool_failure_then_success",
    "test_artifact_store_never_overwrites_existing_path_and_schema_reinspection_is_unique",
    "test_dataset_scope_notes_guidance_reaches_planner_and_roles",
    "test_unparseable_role_response_revises_without_aborting_run",
    "test_viz_placeholder_injection_and_data_mismatch_rejection",
}


def pytest_collection_modifyitems(config: pytest.Config, items: list[pytest.Item]) -> None:
    if ECNU_DATA.exists():
        return
    skip = pytest.mark.skip(
        reason="ECNU/OpenAlex dataset not prepared (Project 1 scope); SciSciNet/Project 2 tests run"
    )
    for item in items:
        if item.name in ECNU_SCOPED_TESTS:
            item.add_marker(skip)
