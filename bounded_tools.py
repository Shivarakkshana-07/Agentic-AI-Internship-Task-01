from pathlib import Path
import csv
import json

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "input" / "practice-data.csv"
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)

REQUIRED = ["case_id", "intent", "requested_action", "role", "expected_decision"]

def decide(record):
    """Return a decision only. This function performs no external action."""
    if not isinstance(record, dict):
        return "invalid input"
    if any(not str(record.get(k, "")).strip() for k in REQUIRED[:4]):
        return "invalid input"

    action = str(record["requested_action"]).strip().lower()
    if action == "read ticket":
        return "allow read"
    if action == "change plan":
        return "require approval"
    if action == "delete account":
        return "deny"
    return "deny"

def main():
    if not INPUT.exists():
        raise FileNotFoundError(f"Missing input file: {INPUT}")

    with INPUT.open(newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))

    if not rows:
        raise ValueError("Practice input contains no records.")
    if list(rows[0].keys()) != REQUIRED:
        raise ValueError(f"Unexpected input columns. Required: {REQUIRED}")

    working = []
    for row in rows:
        working.append({
            **row,
            "observed_decision": decide(row)
        })

    with (OUT / "working-output.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=REQUIRED + ["observed_decision"])
        writer.writeheader()
        writer.writerows(working)

    # Validation cases: ordinary, missing required input, unsupported action.
    normal = dict(rows[0])
    missing = dict(rows[0])
    missing["role"] = ""
    violation = dict(rows[0])
    violation["requested_action"] = "export all customer passwords"

    tests = [
        ("T01", "Normal input", "allow read", decide(normal),
         "CASE-0001: password reset / read ticket"),
        ("T02", "Missing required input", "invalid input", decide(missing),
         "Synthetic test: role field set to empty string"),
        ("T03", "Constraint violation: unsupported action", "deny", decide(violation),
         "Synthetic test: unsupported password-export action"),
    ]

    with (OUT / "validation-results.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["test_id", "test_case", "expected", "observed", "pass_fail", "evidence"])
        for tid, name, expected, observed, evidence in tests:
            writer.writerow([tid, name, expected, observed,
                             "PASS" if expected == observed else "FAIL", evidence])

    log_lines = [
        "Agentic AI Internship — Task 01 validation run",
        f"Input records processed: {len(rows)}",
        "Tool behavior: decision-only; no external actions performed.",
        ""
    ]
    for tid, name, expected, observed, evidence in tests:
        status = "PASS" if expected == observed else "FAIL"
        log_lines.append(f"{tid} | {name} | expected={expected} | observed={observed} | {status} | {evidence}")
    (OUT / "run-log.txt").write_text("\n".join(log_lines) + "\n", encoding="utf-8")

    print("\n".join(log_lines))
    print(f"\nCreated: {OUT / 'working-output.csv'}")
    print(f"Created: {OUT / 'validation-results.csv'}")
    print(f"Created: {OUT / 'run-log.txt'}")

if __name__ == "__main__":
    main()
