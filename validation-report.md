# LAB-001 — Isolated backup and recovery validation

**Version:** 1.0  
**Evidence type:** Actual execution in a temporary-directory lab using fictional records. No company systems were accessed.

## Objective and traceability

Demonstrate a small reproducible procedure supporting the principles behind PR.DS-11 (backups and testing), RC.RP-03 (verify backup integrity before using restoration assets), and RC.RP-05 (verify restored integrity and operating status). The exercise supports proposed action A-04 / R-07 / follow-up F-01 as an illustrative lab demonstration, not real-company or simulated-business-wide closure.

## Procedure

1. Generate three synthetic JSON files (booking, invoice and event checklist) in a fresh temporary directory.
2. Calculate SHA-256 fingerprints of the source records; treat the source manifest as trusted within this lab.
3. Copy the files to a clean backup directory and compare against the manifest before restoring.
4. Create three independent negative cases: modified content, missing file, unexpected file. Confirm each is rejected.
5. Restore the clean backup to a separate temporary folder only if its integrity check passes.
6. Verify all restored hashes and demonstrate representative usability by parsing and comparing JSON contents to the synthetic fixture.

The script uses Python's standard library and performs no network calls or real system changes. Its temporary workspace is automatically cleaned up. It does not overwrite a previously saved report.

## Executed results

| Test ID | Check | Expected | Actual |
|---|---|---|---|
| T-01 | Clean backup against trusted manifest | Accept 3/3 matching files | Pass — 3/3 matched |
| T-02 | Modified backup file | Reject hash mismatch | Pass — modified booking record rejected |
| T-03 | Missing backup file | Reject missing file | Pass — missing invoice record rejected |
| T-04 | Unexpected backup file | Reject unexpected item | Pass — extra record rejected |
| T-05 | Pre-check, restore, post-check and sample usability | Clean backup accepted; 3/3 restored and readable | Pass — 3/3 hashes match and synthetic JSON contents verified |

**Result: 5/5 tests passed.** The negative cases passed because the script correctly rejected invalid backups. This result was produced by running the included script, not manually inventing results. Inspect [lab-results.json](lab-results.json) for the recorded execution timestamp, manifest and detailed machine-generated output.

## Reproduce locally

From the repository root:

```bash
python3 08-validation/backup_restore_lab.py
```

On Windows, if needed use `py` or `python` in place of `python3`. To create a new local report without overwriting the preserved run:

```bash
python3 08-validation/backup_restore_lab.py --output my-lab-results.json
```

Compare the test IDs, result counts, and checksums. The run timestamp will differ. Review the source and explain why each negative test should be rejected before claiming hands-on familiarity.

## Limitations and disposition

- Checksums detect change relative to a trusted reference manifest; this lab does not authenticate or protect the manifest itself.
- This is a local file-copy/recovery sample, not a production backup platform or full business recovery exercise. No actual business service, uptime, recovery time, recovery point, retention, authorization controls, ransomware resilience or legal obligations were tested.
- Sample JSON usability is not proof that an actual booking application, payment service or business operation has returned to normal.
- The lab provides procedural evidence only. R-07 remains open; RC.RP-05 remains unassessed in the case profile because there is no scope-matched business/system validation. No actual or modeled-business residual risk reduction is claimed.

Artifacts: [Python harness](backup_restore_lab.py), [machine-generated results](lab-results.json).
