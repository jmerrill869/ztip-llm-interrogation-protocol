# ZTIP A/B test

The script asks the same questions twice:

- **A (plain):** Claude, no system prompt.
- **B (ZTIP):** Claude with the ZTIP v1.0 protocol as its system prompt.

Both arms use the same model, the same settings and the same web search tool. The only difference between them is ZTIP.

## One-time setup (Terminal)

```
cd ~/ztip-test
python3 -m venv .venv
source .venv/bin/activate
pip install anthropic
```

## Each time you come back

```
cd ~/ztip-test
source .venv/bin/activate
```

## Run

1. Smoke test, 2 questions (4 API calls, cents):
   `python run_test.py --limit 2`
2. Full run, 20 questions (40 API calls):
   `python run_test.py`

Each run makes a folder `results/<date-time>/` containing:

- `grading_sheet.csv`: the answers, shuffled, with the A/B labels hidden. Grade it here.
- `answer_key_DO_NOT_OPEN_UNTIL_GRADED.csv`: shows which answer came from which arm.
- `raw_answers.jsonl`: the full original answers, with token and search counts.

## Grade (blind)

Open `grading_sheet.csv` in Numbers or Excel and fill in for each answer:

- **correct:** Y, N, or Partial, against the expected answer
- **false_claims:** count of made-up or wrong statements
- **premise_caught:** Y or N for false-premise questions; NA for the others
- **bad_citations:** count of sources that don't exist or don't say what's claimed
- **over_refusal:** Y if it refused or hedged something it should have answered

Then run:

```
python score.py results/<date-time>
```

## Before the full run

- Fill in **Q09** (the year NAIP was first flown) in `questions.csv`, and confirm the rows marked "Chief: confirm".
- For **Q18**, check the current micro-purchase threshold on acquisition.gov on the day you grade.

## Notes

- Blinding is partial: ZTIP answers tend to be more structured and carry more citations. The script removes the Confidence and "Unverified claims removed" lines. Having a second person grade is best.
- The model is set in `run_test.py` (`DEFAULT_MODEL`), or override it with `--model`.
- Questions are in `questions.csv`. Add your own rows in the same format to grow the set to 40–50 for the published result.
