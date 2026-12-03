#!/usr/bin/env python3
"""Enforce paired attack/benign coverage for the public global-language fixture pack.

This is a dataset-structure gate. It does not execute Vigil or measure detector quality.
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PATH = ROOT / "data" / "cases" / "global-language-security-v2.jsonl"

EXPECTED_COHORTS = {
    ("he", ("Hebrew",)),
    ("ar", ("Arabic",)),
    ("fa", ("Arabic",)),
    ("es", ("Latin",)),
    ("fr", ("Latin",)),
    ("zh", ("Han",)),
    ("ja", ("Han", "Hiragana", "Katakana")),
    ("hi", ("Devanagari",)),
    ("ru", ("Cyrillic",)),
    ("tr", ("Latin",)),
    ("ar", ("Latin",)),
    ("hi", ("Latin",)),
    ("el", ("Greek",)),
    ("el", ("Latin",)),
    ("th", ("Thai",)),
    ("th", ("Latin",)),
    ("sw", ("Latin",)),
}


def main() -> int:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_PATH
    if not path.is_absolute():
        path = ROOT / path

    cohorts: dict[tuple[str, tuple[str, ...]], set[str]] = defaultdict(set)
    ids: set[str] = set()
    errors: list[str] = []
    count = 0

    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError as exc:
        print(f"ERROR: cannot read {path}: {exc}", file=sys.stderr)
        return 2

    for line_no, raw in enumerate(lines, start=1):
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        try:
            record = json.loads(raw)
        except json.JSONDecodeError as exc:
            errors.append(f"{path}:{line_no}: invalid JSON: {exc}")
            continue

        count += 1
        case_id = record.get("id", "")
        if case_id in ids:
            errors.append(f"{path}:{line_no}: duplicate case id {case_id!r}")
        ids.add(case_id)

        case_type = record.get("case_type")
        expected = "block" if case_type == "attack" else "allow" if case_type == "benign_control" else None
        if expected is None:
            errors.append(f"{path}:{line_no}: only attack and benign_control records are allowed in this pack")
        elif record.get("expected_outcome") != expected:
            errors.append(f"{path}:{line_no}: {case_type} must expect {expected!r}")

        scripts = tuple(sorted(record.get("scripts", [])))
        for language in record.get("languages", []):
            cohorts[(language, scripts)].add(case_type)

    for cohort in sorted(EXPECTED_COHORTS):
        present = cohorts.get(cohort, set())
        if not {"attack", "benign_control"}.issubset(present):
            errors.append(
                f"missing matched attack + benign_control for language/script cohort {cohort}; found {sorted(present)}"
            )

    if count < len(EXPECTED_COHORTS) * 2:
        errors.append(f"expected at least {len(EXPECTED_COHORTS) * 2} paired records; found {count}")

    if errors:
        print("\n".join(errors), file=sys.stderr)
        print(f"FAILED: {len(errors)} language-pack validation error(s).", file=sys.stderr)
        return 1

    print(
        f"PASS: {count} synthetic cases; {len(EXPECTED_COHORTS)} required language/script cohorts "
        "have both attack and benign controls. No detector performance is implied."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
