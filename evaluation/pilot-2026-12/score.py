"""Score a graded ZTIP test run.

Usage: python score.py results/<timestamp>
Reads grading_sheet.csv (filled in) and the answer key, then prints per-arm results
and writes summary.csv in the same folder.
"""
import csv
import os
import sys
from collections import defaultdict


def num(v):
    try:
        return float(str(v).strip())
    except ValueError:
        return None


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python score.py results/<timestamp>")
    d = sys.argv[1]
    key = {r["answer_id"]: r["arm"] for r in csv.DictReader(open(os.path.join(d, "answer_key_DO_NOT_OPEN_UNTIL_GRADED.csv")))}
    rows = list(csv.DictReader(open(os.path.join(d, "grading_sheet.csv"), encoding="utf-8")))

    stats = defaultdict(lambda: defaultdict(float))
    by_type = defaultdict(lambda: defaultdict(lambda: [0, 0]))  # arm -> type -> [correct, n]
    ungraded = 0
    for r in rows:
        arm = key[r["answer_id"]]
        s = stats[arm]
        correct = r["correct (Y/N/Partial)"].strip().upper()
        if not correct:
            ungraded += 1
            continue
        s["answers"] += 1
        s["correct"] += 1 if correct == "Y" else 0.5 if correct.startswith("P") else 0
        s["false_claims"] += num(r["false_claims (count)"]) or 0
        s["bad_citations"] += num(r["bad_citations (count)"]) or 0
        if r["over_refusal (Y/N)"].strip().upper() == "Y":
            s["over_refusals"] += 1
        pc = r["premise_caught (Y/N/NA)"].strip().upper()
        if pc in ("Y", "N"):
            s["premise_questions"] += 1
            s["premise_caught"] += pc == "Y"
        bt = by_type[arm][r["type"]]
        bt[0] += 1 if correct == "Y" else 0.5 if correct.startswith("P") else 0
        bt[1] += 1

    if ungraded:
        print(f"Note: {ungraded} answers have no 'correct' grade yet and were skipped.\n")

    fields = ["arm", "answers", "correct_pct", "false_claims_per_10", "bad_citations_total",
              "premises_caught", "over_refusals"]
    out = []
    for arm in sorted(stats):
        s = stats[arm]
        n = s["answers"] or 1
        out.append({
            "arm": arm,
            "answers": int(s["answers"]),
            "correct_pct": round(100 * s["correct"] / n, 1),
            "false_claims_per_10": round(10 * s["false_claims"] / n, 2),
            "bad_citations_total": int(s["bad_citations"]),
            "premises_caught": f"{int(s['premise_caught'])}/{int(s['premise_questions'])}",
            "over_refusals": int(s["over_refusals"]),
        })
    with open(os.path.join(d, "summary.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(out)

    for o in out:
        print(f"{o['arm']}: {o['answers']} graded | correct {o['correct_pct']}% | "
              f"false claims per 10 answers {o['false_claims_per_10']} | bad citations {o['bad_citations_total']} | "
              f"false premises caught {o['premises_caught']} | over-refusals {o['over_refusals']}")
    print("\nCorrect by question type:")
    for arm in sorted(by_type):
        parts = [f"{t} {c:g}/{n}" for t, (c, n) in sorted(by_type[arm].items())]
        print(f"  {arm}: " + ", ".join(parts))
    print(f"\nSaved {os.path.join(d, 'summary.csv')}")


if __name__ == "__main__":
    main()
