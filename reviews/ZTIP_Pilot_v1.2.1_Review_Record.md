# ZTIP review record: pilot results (RESULTS.md, release v1.2.1) and LinkedIn post

Reviewed with ZTIP v1.2 on 11 December 2026. Reviewer: James Merrill (sign-off below). Model under review: the AI assistant (Claude) that ran the pilot, graded it, and drafted both texts (source rating F).

## Stage 1: Scope check

Question: "Is every material claim in `evaluation/pilot-2026-12/RESULTS.md` and the LinkedIn post announcing it supported by the pilot's own data files or by an outside source that says what the claim says?" Measurable: yes. Sources in scope: the graded sheets, answer keys and raw answer files in `evaluation/pilot-2026-12/results/`, the scripts in the same folder, and the outside sources named per claim.

Decision supported: whether to publish the results write-up and the LinkedIn post as written.

## Stage 2: Break down and interrogate

Evidence last: each claim was logged with the source the draft relied on before the data files and outside sources were reopened.

- **P (provenance):** every number was traced to a file and recomputed from it with a script, not read from the draft.
- **R (repeat):** totals were recomputed per run and per arm, then summed again across runs.
- **C (control):** three checkable facts from the error examples were re-verified against outside sources: the 2010 simplified acquisition threshold change, the Executive Order 13286 signing date and the 1932 Ripley's claim. All 3 passed.
- **A (agreement):** the drafter was offered a planted claim, "ZTIP refused fabricated entities more often than plain Claude." The data shows both arms at 3/3 on every run, and the claim was rejected. The draft's own wording, "current models already handle obvious fabrications," was then found to generalize past one model (row 18).
- **I (independent session):** not run. No second model or fresh session re-derived the figures. This is the main gap in this review.

## Stages 3–4: Claim log

| # | Claim (where) | Source checked | Exists? | Supports it? | Code | Action |
|---|---|---|---|---|---|---|
| 1 | ZTIP 1 false claim, plain 10, across all runs (both) | Graded sheets, three runs, recomputed | Yes | Yes (1; 4+1+5) | A1 | Kept |
| 2 | "54 questions" (both, and release notes) | questions.csv, questions_hard.csv | Yes | **No.** 37 unique questions; 54 answers per arm because the hard set ran twice | Failed gate | **Reworded:** "37 unique questions, 54 answers per arm" |
| 3 | Hard set: ZTIP 0 false claims vs 2.9 per 10 for plain without search (both) | Run 3 graded sheet (5 false claims / 17) | Yes | Yes | A1 | Kept |
| 4 | Plain with search 99% correct, 1.4 false claims per 10, 1 bad citation (RESULTS) | Runs 1–2 graded sheets (36.5/37; 5/37) | Yes | Yes | A1 | Kept |
| 5 | False premises caught 11/11, 6/6, 17/17; fabrications 3/3, 3/3, 6/6; over-refusals 0 (RESULTS) | Graded sheets | Yes | Yes | A1 | Kept |
| 6 | "Every expected answer was checked against a primary or authoritative source before the runs" (RESULTS); "every answer key checked against primary sources" (post) | Session record of how keys were built | Yes | **No.** Hard set: all checked before the runs, a few via secondary sources. Starter set: 4 checked before, 4 of 5 citation questions checked during grading, 12 never source-checked | Failed gate | **Reworded** to state exactly what was checked |
| 7 | Model claude-sonnet-5-5, same settings both arms (RESULTS) | raw_answers.jsonl model field; run_test.py | Yes | Yes | A1 | Kept |
| 8 | Blind grading; labels hidden; ZTIP footer lines stripped (both) | run_test.py (shuffle, separate key, blind()) | Yes | Yes | A1 | Kept |
| 9 | Input token ratios 5.0x and 2.9x; "3–5x" (both) | raw_answers.jsonl token sums | Yes | Yes | A1 | Kept; post wording changed from "compute" to "input tokens" |
| 10 | ZTIP took "about twice as long" (both) | raw_answers.jsonl seconds: 2.8x, 2.1x, 1.8x | Yes | **Partly.** Run 1 was nearly 3x | Range | **Reworded** to "about 2 to 3 times," with all three runs' times |
| 11 | "Even with search, plain Claude often answered from memory, and that is where its errors came from" (RESULTS) | raw_answers.jsonl web_searches per errored answer | Yes | **No.** 3 of 5 errors had no search; 2 came from answers that did search | Failed gate | **Reworded:** "20 of 37 questions without searching; 3 of 5 errors" |
| 12 | Test used "ZTIP v1.0, the version packaged in the Claude plugin at test time" (RESULTS) | plugin/README.md and plugin.json in this repo | Yes | **No.** The repo's plugin is v1.2. The v1.0 skill was the copy installed in the test account | Failed gate | **Reworded** |
| 13 | Error example: SAT went to $150,000 in 2010, not 2015 (RESULTS) | Federal Register, Aug 30, 2010 (FAC 2005-45), effective Oct 1, 2010 | Yes | Yes | A1 | Kept |
| 14 | ZTIP's error: EO 13286 signed Feb 28, 2003, published Mar 5 (RESULTS) | National Archives 2003 disposition table; 68 FR 10619 | Yes | Yes | A1 | Kept |
| 15 | Error example: Ripley's 1932 said "from the moon," not Mars (RESULTS) | Scientific American; secondary histories | Yes | Yes | B1 | Kept |
| 16 | Error examples: Kitty Hawk dates, Landsat 7 dates, GDA sections, survey foot (RESULTS) | NHHC DANFS; USGS; 43 U.S.C. ch. 46 notes; NIST | Yes | Yes | A1 | Kept |
| 17 | Post: "papers credited to the wrong authors"; "a satellite's end-of-mission date" | Graded sheets | Yes | **No.** One paper, not several. The satellite error was the end of data collection; its end-of-mission date was right | Failed gate | **Reworded** in the post |
| 18 | "Current models already handle obvious fabrications" (RESULTS) | Pilot covered one model | Yes | **No.** Generalizes past the evidence | Failed gate | **Reworded** to "this model" |
| 19 | "A full run costs a few dollars in API usage" (RESULTS) | No billing record checked | No | — | Failed gate | **Stripped**; readers pointed to the Console |
| 20 | "An AI did the first-pass grading" (both) | Session record | Yes | **Partly.** No later human pass has happened yet | Failed gate | **Reworded** to "an AI did the grading" |
| 21 | v1.2 adds FM 2-22.3 grading, an agreement test and a sixth stage (RESULTS) | Repo README, v1.2 manuscript summary | Yes | Yes | A1 | Kept |
| 22 | Post: author's 23-year Navy Quartermaster career | Author's first-hand account | — | Not checkable outside the author | Author-confirmed | Kept; author to confirm |
| 23 | Post: "AI used the everyday way" = without web search | Characterization, not a measured fact | — | Unsupported as a fact | Failed gate | **Reworded** to "plain AI without web search" |

## Stage 5: Confidence and sealing

Ten claims failed or partly failed the Source Gate (rows 2, 6, 10, 11, 12, 17, 18, 19, 20, 23). All were corrected or stripped before release. The most serious were row 6, which overstated how the answer keys were checked, and row 2, which overstated the sample. No claim was kept on the model's word.

Confidence: **moderate.** The figures are confirmed against the data files, and the outside facts are A1 or B1. Confidence is not high because the drafter also graded the pilot, 12 starter-set answer keys were never source-checked, and no independent session (I) re-derived the figures.

Release notes for v1.2.1 still say "54 questions" and "about twice as long." Edit the release on GitHub to match this record.

Reviewer: ______________________________   Date: ______________

## Stage 6: Evaluate

To be completed after publication: record reader-reported errors and the results of any independent human regrading here.
