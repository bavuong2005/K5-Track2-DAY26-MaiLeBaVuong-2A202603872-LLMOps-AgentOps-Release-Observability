"""Boundary and evidence checks for release decisions."""

import pytest

from lab.bundle import compute_digest
from lab.drift import psi
from lab.gate import REQUIRED_METRICS, decide


@pytest.mark.parametrize("side", ["baseline", "candidate"])
@pytest.mark.parametrize("missing", REQUIRED_METRICS)
def test_missing_evidence_takes_precedence_over_quality_failure(policy, metrics, side, missing):
    pair = {"baseline": metrics(), "candidate": metrics(tool_error_rate=1.0)}
    pair[side][missing] = None
    assert decide(pair["baseline"], pair["candidate"], policy)["decision"] == "INCONCLUSIVE"


def test_coverage_just_below_minimum_cannot_promote(policy, metrics):
    g = decide(metrics(), metrics(judge_coverage=policy["min_judge_coverage"] - 1e-10), policy)
    assert g["decision"] == "INCONCLUSIVE"


@pytest.mark.parametrize("metric", ["p95_latency_ms", "cost_per_item_usd"])
def test_zero_baseline_denominator_is_inconclusive(policy, metrics, metric):
    assert decide(metrics(**{metric: 0}), metrics(), policy)["decision"] == "INCONCLUSIVE"


def test_digest_sorts_nested_keys_but_distinguishes_missing_and_null():
    a = {"model": "mini", "params": {"a": 1, "nested": {"x": 2, "y": 3}}}
    b = {"params": {"nested": {"y": 3, "x": 2}, "a": 1}, "model": "mini"}
    assert compute_digest(a) == compute_digest(b)
    assert compute_digest(a) != compute_digest({**a, "tools": None})


def test_psi_handles_missing_categories_and_identity():
    assert psi({"a": 1}, {"a": 1}) == 0
    assert psi({"a": 1}, {"b": 1}) > 0
    assert psi({"a": 1}, {"b": 1}) == pytest.approx(psi({"b": 1}, {"a": 1}))
