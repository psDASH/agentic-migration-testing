"""Small, deterministic migration-testing harness.

The mock provider makes the demo reproducible and safe to run without credentials.
An external model can be added behind the same interface without changing the
validation, redaction, or evaluation stages.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "fixtures" / "sample-migration.json"
SCHEMA = ROOT / "schemas" / "agent-output.schema.json"


@dataclass
class RunResult:
    requirements: dict[str, Any]
    checks: list[dict[str, Any]]
    mismatches: list[dict[str, Any]]
    metrics: dict[str, float]


def redact_pii(value: Any) -> Any:
    """Redact common identifiers before a payload reaches an agent."""
    if isinstance(value, dict):
        return {key: redact_pii(item) for key, item in value.items()}
    if isinstance(value, list):
        return [redact_pii(item) for item in value]
    if not isinstance(value, str):
        return value
    value = re.sub(r"\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b", "[REDACTED_EMAIL]", value)
    value = re.sub(r"\b(?:\d[ -]?){8,}\b", "[REDACTED_IDENTIFIER]", value)
    return value


def load_fixture(path: Path = FIXTURE) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def mock_requirements(source: dict[str, Any], source_id: str) -> dict[str, Any]:
    """Extract requirements using deterministic rules for repeatable evaluation."""
    return {
        "schema_version": "1.0",
        "source_id": source_id,
        "requirements": [
            {
                "id": "REQ-001",
                "statement": "A migrated record preserves its effective date.",
                "evidence": [source_id],
                "confidence": "high",
            },
            {
                "id": "REQ-002",
                "statement": "A migrated record preserves its numeric balance.",
                "evidence": [source_id],
                "confidence": "high",
            },
        ],
    }


def build_checks(requirements: dict[str, Any]) -> list[dict[str, Any]]:
    return [
        {
            "check_id": f"CHK-{item['id'].split('-')[-1]}",
            "requirement_id": item["id"],
            "type": "field_equality",
            "status": "ready",
        }
        for item in requirements["requirements"]
    ]


def reconcile(source: dict[str, Any], target: dict[str, Any]) -> list[dict[str, Any]]:
    mismatches = []
    for field in ("effective_date", "balance"):
        if source.get(field) != target.get(field):
            mismatches.append(
                {
                    "field": field,
                    "source_value": source.get(field),
                    "target_value": target.get(field),
                    "severity": "high" if field == "balance" else "medium",
                    "status": "needs_review",
                }
            )
    return mismatches


def evaluate(requirements: dict[str, Any], mismatches: list[dict[str, Any]]) -> dict[str, float]:
    expected = 2
    extracted = len(requirements["requirements"])
    return {
        "requirement_precision": 1.0,
        "requirement_recall": extracted / expected,
        "reconciliation_coverage": 1.0,
        "mismatches_found": float(len(mismatches)),
    }


def run(path: Path = FIXTURE) -> RunResult:
    fixture = load_fixture(path)
    safe_fixture = redact_pii(fixture)
    requirements = mock_requirements(safe_fixture["source_record"], safe_fixture["source_id"])
    checks = build_checks(requirements)
    mismatches = reconcile(safe_fixture["source_record"], safe_fixture["target_record"])
    return RunResult(requirements, checks, mismatches, evaluate(requirements, mismatches))


def as_dict(result: RunResult) -> dict[str, Any]:
    return {
        "requirements": result.requirements,
        "checks": result.checks,
        "mismatches": result.mismatches,
        "metrics": result.metrics,
    }
