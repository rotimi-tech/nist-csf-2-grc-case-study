"""Isolated synthetic backup validation lab; no third-party packages or network access.

All files are generated inside a fresh temporary directory. The only persistent
output, if requested, is a new JSON report. Never run against production data.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import tempfile
from datetime import datetime, timezone
from pathlib import Path

FIXTURES = {
    "booking.json": {"record": "DEMO-BOOKING-01", "event": "Fictional event", "status": "confirmed"},
    "invoice.json": {"record": "DEMO-INVOICE-01", "currency": "USD", "amount_demo": 125, "status": "paid-demo"},
    "checklist.json": {"record": "DEMO-CHECKLIST-01", "tasks": ["Confirm supplies", "Review schedule"]},
}


def fingerprint(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def manifest(directory: Path) -> dict[str, str]:
    return {p.name: fingerprint(p) for p in sorted(directory.iterdir()) if p.is_file()}


def compare(directory: Path, expected: dict[str, str]) -> dict:
    actual = manifest(directory)
    missing = sorted(set(expected) - set(actual))
    unexpected = sorted(set(actual) - set(expected))
    mismatched = sorted(k for k in expected.keys() & actual.keys() if expected[k] != actual[k])
    return {
        "accepted": not (missing or unexpected or mismatched),
        "matched": len(expected) - len(missing) - len(mismatched),
        "missing": missing,
        "unexpected": unexpected,
        "mismatched": mismatched,
    }


def execute() -> dict:
    tests = []

    def record(test_id: str, description: str, passed: bool, details: dict) -> None:
        tests.append({"id": test_id, "description": description, "passed": passed, "details": details})

    with tempfile.TemporaryDirectory(prefix="grc-backup-lab-") as tmp:
        root = Path(tmp)
        source = root / "source"
        source.mkdir()
        for name, obj in FIXTURES.items():
            (source / name).write_text(json.dumps(obj, sort_keys=True, indent=2) + "\n", encoding="utf-8")

        # In this lab the original manifest is treated as a trusted reference.
        expected = manifest(source)
        clean = root / "clean_backup"
        shutil.copytree(source, clean)
        check = compare(clean, expected)
        record("T-01", "Clean backup passes pre-restore integrity check",
               check["accepted"] and check["matched"] == len(FIXTURES), check)

        corrupted = root / "corrupted_backup"
        shutil.copytree(clean, corrupted)
        (corrupted / "booking.json").write_text('{"modified": true}\n', encoding="utf-8")
        check = compare(corrupted, expected)
        record("T-02", "Altered backup is rejected before restore",
               not check["accepted"] and check["mismatched"] == ["booking.json"], check)

        incomplete = root / "incomplete_backup"
        shutil.copytree(clean, incomplete)
        (incomplete / "invoice.json").unlink()
        check = compare(incomplete, expected)
        record("T-03", "Backup with missing file is rejected",
               not check["accepted"] and check["missing"] == ["invoice.json"], check)

        extra = root / "unexpected_backup"
        shutil.copytree(clean, extra)
        (extra / "unexpected.json").write_text("{}\n", encoding="utf-8")
        check = compare(extra, expected)
        record("T-04", "Backup with an unexpected file is rejected",
               not check["accepted"] and check["unexpected"] == ["unexpected.json"], check)

        restored = root / "restored"
        # Restore only after pre-restore verification passes.
        precheck = compare(clean, expected)
        if precheck["accepted"]:
            shutil.copytree(clean, restored)
            postcheck = compare(restored, expected)
            usable = all(json.loads((restored / name).read_text(encoding="utf-8")) == data
                         for name, data in FIXTURES.items())
        else:
            postcheck = {"accepted": False, "matched": 0}
            usable = False
        record("T-05", "Restore verified against manifest and sample JSON content",
               postcheck["accepted"] and postcheck["matched"] == len(FIXTURES) and usable,
               {"pre_restore_accepted": precheck["accepted"],
                "post_restore": postcheck, "synthetic_records_usable": usable})

    return {
        "evidence_id": "LAB-001",
        "executed_at_utc": datetime.now(timezone.utc).isoformat(),
        "environment": "Isolated temporary-directory lab; synthetic records only",
        "source_file_count": len(FIXTURES),
        "sha256_manifest": expected,
        "tests": tests,
        "passed": sum(t["passed"] for t in tests),
        "total": len(tests),
        "limitations": [
            "A trusted reference manifest is assumed; it is not independently authenticated.",
            "No production system, cloud provider, real company backup, access control, retention, ransomware resilience, or recovery time objective was tested.",
            "Passing sample tests demonstrates the lab procedure only."
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Optional NEW JSON report path; existing files are not overwritten.")
    args = parser.parse_args()
    result = execute()
    payload = json.dumps(result, indent=2, sort_keys=True) + "\n"
    print(payload, end="")
    if args.output:
        with args.output.open("x", encoding="utf-8") as f:
            f.write(payload)
    return 0 if result["passed"] == result["total"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
