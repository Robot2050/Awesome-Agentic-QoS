#!/usr/bin/env python3
"""Validate the literature corpus and its coverage in the README."""

import json
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parents[1]
CORPUS = ROOT / "data" / "papers.jsonl"
README = ROOT / "README.md"

REQUIRED_FIELDS = {
    "id", "short", "title", "year", "venue", "paper",
    "F", "L", "Q", "E", "V", "sections",
}
TEXT_FIELDS = {"id", "short", "title", "venue", "paper"}
F_LABELS = {f"F{i}" for i in range(1, 9)}
L_LABELS = {f"L{i}" for i in range(1, 6)}
Q_LABELS = {f"Q{i}" for i in range(1, 8)}
E_LABELS = {f"E{i}" for i in range(1, 6)}
V_LABELS = {f"V{i}" for i in range(1, 7)}
SECTIONS = {f"S{i}" for i in range(1, 12)}


def valid_https_url(value):
    if not isinstance(value, str):
        return False
    parsed = urlsplit(value)
    return parsed.scheme == "https" and bool(parsed.netloc)


def validate_label_list(value, vocabulary, maximum, location, errors, field):
    if not isinstance(value, list) or not value or len(value) > maximum:
        errors.append(f"{location}: {field} must contain 1 to {maximum} labels")
        return
    if any(label not in vocabulary for label in value):
        errors.append(f"{location}: invalid {field} labels {value}")
    if len(value) != len(set(value)):
        errors.append(f"{location}: duplicate labels in {field}")


def main():
    errors = []
    records = []

    if not CORPUS.is_file():
        print(f"Missing corpus: {CORPUS}")
        return 1
    if not README.is_file():
        print(f"Missing README: {README}")
        return 1

    for line_number, line in enumerate(
        CORPUS.read_text(encoding="utf-8").splitlines(), start=1
    ):
        location = f"Line {line_number}"
        if not line.strip():
            errors.append(f"{location}: blank lines are not allowed")
            continue
        try:
            record = json.loads(line)
        except json.JSONDecodeError as exc:
            errors.append(f"{location}: invalid JSON: {exc.msg}")
            continue
        if not isinstance(record, dict):
            errors.append(f"{location}: each record must be a JSON object")
            continue

        short = record.get("short", f"line {line_number}")
        location = f"Line {line_number} ({short})"
        missing = REQUIRED_FIELDS - record.keys()
        extra = record.keys() - REQUIRED_FIELDS - {"code"}
        if missing:
            errors.append(f"{location}: missing fields {sorted(missing)}")
        if extra:
            errors.append(f"{location}: unsupported fields {sorted(extra)}")

        for field in TEXT_FIELDS:
            if not isinstance(record.get(field), str) or not record.get(field, "").strip():
                errors.append(f"{location}: {field} must be a nonempty string")
        if not isinstance(record.get("year"), int) or isinstance(record.get("year"), bool):
            errors.append(f"{location}: year must be an integer")

        for field in ("paper", "code"):
            if field in record and not valid_https_url(record[field]):
                errors.append(f"{location}: {field} must be a valid HTTPS URL")

        validate_label_list(record.get("F"), F_LABELS, 2, location, errors, "F")
        validate_label_list(record.get("Q"), Q_LABELS, 2, location, errors, "Q")
        validate_label_list(
            record.get("sections"), SECTIONS, len(SECTIONS), location, errors, "sections"
        )
        for field, vocabulary in (("L", L_LABELS), ("E", E_LABELS), ("V", V_LABELS)):
            if record.get(field) not in vocabulary:
                errors.append(f"{location}: invalid {field} label {record.get(field)!r}")

        records.append(record)

    for field in ("id", "short"):
        values = [r.get(field) for r in records if isinstance(r.get(field), str)]
        for value, count in Counter(values).items():
            if count > 1:
                errors.append(f"Duplicate {field}: {value} occurs {count} times")

    readme = README.read_text(encoding="utf-8")
    for index, record in enumerate(records, start=1):
        paper = record.get("paper")
        if isinstance(paper, str) and paper not in readme:
            errors.append(f"Record {index} ({record.get('short')}): paper URL missing from README")

    if errors:
        print(f"Validation failed with {len(errors)} error(s):")
        for error in errors:
            print(f"  - {error}")
        return 1

    print(f"Validated {len(records)} literature records; README coverage is complete.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
