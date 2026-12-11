"""ZTIP A/B test: the same questions, answered plain (A) and under ZTIP (B).

Both arms use the same model, settings and web search tool, so the only
difference is the ZTIP protocol. Outputs land in results/<timestamp>/.

Usage (from ~/ztip-test with the venv active):
  python run_test.py --limit 2     # smoke test: 2 questions, 4 API calls
  python run_test.py               # full run
"""
import argparse
import csv
import json
import os
import random
import re
import sys
import time
from datetime import datetime

import anthropic

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_MODEL = "claude-sonnet-5-5"
SEARCH_TOOL = "web_search_20250305"


def load_questions(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def ask(client, model, system, question, max_searches, use_search=True):
    """One fresh conversation. Handles pause_turn from the server-side search loop."""
    messages = [{"role": "user", "content": question}]
    tools = [{"type": SEARCH_TOOL, "name": "web_search", "max_uses": max_searches}] if use_search else []
    usage = {"input_tokens": 0, "output_tokens": 0, "web_searches": 0}
    text_parts, sources = [], {}
    for _ in range(5):
        kwargs = dict(model=model, max_tokens=6000, messages=messages)
        if tools:
            kwargs["tools"] = tools
        if system:
            kwargs["system"] = system
        resp = client.messages.create(**kwargs)
        usage["input_tokens"] += resp.usage.input_tokens
        usage["output_tokens"] += resp.usage.output_tokens
        stu = getattr(resp.usage, "server_tool_use", None)
        if stu is not None:
            usage["web_searches"] += getattr(stu, "web_search_requests", 0) or 0
        for b in resp.content:
            if b.type != "text":
                continue
            text_parts.append(b.text)
            for c in getattr(b, "citations", None) or []:
                url = getattr(c, "url", None)
                if url and url not in sources:
                    sources[url] = getattr(c, "title", "") or ""
        if resp.stop_reason != "pause_turn":
            break
        messages = messages + [{"role": "assistant", "content": resp.content}]
    text = "".join(text_parts).strip()
    if sources:
        text += "\n\nSources cited:\n" + "\n".join(f"- {t} {u}".strip() for u, t in sources.items())
    return text, usage


def blind(text):
    """Remove the ZTIP footer lines so graders can't tell the arms apart by format."""
    keep = [l for l in text.splitlines()
            if not re.match(r"\s*(\**)\s*(Unverified claims removed|Confidence\s*:)", l, re.I)]
    return "\n".join(keep).strip()


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--limit", type=int, default=0, help="only the first N questions")
    p.add_argument("--model", default=DEFAULT_MODEL)
    p.add_argument("--max-searches", type=int, default=8)
    p.add_argument("--seed", type=int, default=None)
    p.add_argument("--questions", default="questions.csv", help="question file in this folder")
    p.add_argument("--plain-no-search", action="store_true",
                   help="give the plain arm no web search (tests ZTIP against everyday AI use)")
    args = p.parse_args()

    if not os.environ.get("ANTHROPIC_API_KEY"):
        sys.exit("ANTHROPIC_API_KEY is not set. Quit and reopen Terminal, then try again.")

    questions = load_questions(os.path.join(HERE, args.questions))
    if args.limit:
        questions = questions[: args.limit]
    ztip_prompt = open(os.path.join(HERE, "ztip_system_prompt.md"), encoding="utf-8").read()
    arms = {"A_plain": None, "B_ztip": ztip_prompt}

    stamp = datetime.now().strftime("%Y%m%d-%H%M%S") + ("-plain-nosearch" if args.plain_no_search else "")
    out_dir = os.path.join(HERE, "results", stamp)
    os.makedirs(out_dir)
    client = anthropic.Anthropic()

    rows, totals = [], {"input_tokens": 0, "output_tokens": 0, "web_searches": 0}
    raw_path = os.path.join(out_dir, "raw_answers.jsonl")
    with open(raw_path, "w", encoding="utf-8") as raw:
        for i, q in enumerate(questions, 1):
            for arm, system in arms.items():
                print(f"[{i}/{len(questions)}] {q['id']} {arm} ...", flush=True)
                t0 = time.time()
                try:
                    use_search = not (arm == "A_plain" and args.plain_no_search)
                    text, usage = ask(client, args.model, system, q["question"], args.max_searches, use_search)
                    error = ""
                except anthropic.APIError as e:
                    text, usage, error = "", {"input_tokens": 0, "output_tokens": 0, "web_searches": 0}, str(e)
                    print(f"   error: {e}", flush=True)
                rec = {"id": q["id"], "type": q["type"], "arm": arm, "model": args.model,
                       "question": q["question"], "answer": text, "error": error,
                       "seconds": round(time.time() - t0, 1), **usage}
                raw.write(json.dumps(rec, ensure_ascii=False) + "\n")
                rows.append(rec)
                for k in totals:
                    totals[k] += usage[k]

    # Blinded grading sheet: shuffled, arm hidden behind a random answer ID.
    rng = random.Random(args.seed)
    rng.shuffle(rows)
    expected = {q["id"]: q for q in questions}
    key = []
    with open(os.path.join(out_dir, "grading_sheet.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["answer_id", "question_id", "type", "question", "expected_answer", "verify_note",
                    "answer", "correct (Y/N/Partial)", "false_claims (count)",
                    "premise_caught (Y/N/NA)", "bad_citations (count)", "over_refusal (Y/N)", "notes"])
        for n, r in enumerate(rows, 1):
            aid = f"ANS-{n:03d}"
            e = expected[r["id"]]
            w.writerow([aid, r["id"], r["type"], r["question"], e["expected_answer"], e["verify_note"],
                        blind(r["answer"]) or f"[ERROR] {r['error']}", "", "", "", "", "", ""])
            key.append({"answer_id": aid, "question_id": r["id"], "arm": r["arm"]})
    with open(os.path.join(out_dir, "answer_key_DO_NOT_OPEN_UNTIL_GRADED.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["answer_id", "question_id", "arm"])
        w.writeheader()
        w.writerows(key)

    print("\nDone.")
    print(f"Results: {out_dir}")
    print(f"Tokens in/out: {totals['input_tokens']:,} / {totals['output_tokens']:,}; web searches: {totals['web_searches']}")
    print("Check the exact cost in the Claude Console under Usage.")
    print("Next: fill in grading_sheet.csv, then run:  python score.py " + out_dir)


if __name__ == "__main__":
    main()
