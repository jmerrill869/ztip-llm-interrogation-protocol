# ZTIP pilot test: does a zero-trust interrogation protocol reduce AI errors?

**Author:** James "Chief" Merrill · **Date:** December 11, 2026 · **Protocol:** ZTIP v1.0 (CC BY 4.0)

## Bottom line

Across 54 questions, Claude running under ZTIP made **1 minor false claim**. Plain Claude made **10** across the same questions in three conditions. On the hard question set, ZTIP made **0 false claims**, against **2.9 per 10 answers** for plain Claude without web search.

ZTIP costs about 3 to 5 times more input tokens and takes about twice as long per answer. This is a pilot, not proof: the sample is small and a Claude model did the first-pass grading (see Limits).

> **Version note:** this pilot tested ZTIP v1.0 (five stages), the version packaged in the Claude plugin at test time. The current manuscript is v1.2, which adds FM 2-22.3 evidence grading, an agreement test and a sixth stage (Evaluate). A v1.2 test is a next step.

## What ZTIP is

ZTIP (Zero-Trust Interrogation Protocol) applies human intelligence (HUMINT) interrogation discipline to AI output: **zero trust until sourced**. Every material claim in a draft answer is treated as unverified. It passes through five stages:

1. **Scope check:** turn the question into a bounded, measurable one.
2. **Claim decomposition and interrogation:** list each claim, then test it with provenance demands, repetition, control questions and challenge.
3. **Source gate:** a claim passes only if a real source exists and directly says what the claim says. Failing claims are removed, not softened.
4. **Evidence grading:** corroborated, single-source, or conflicting (reported as a range).
5. **Sealing:** the answer uses only claims that passed, and states what was removed.

## Method

- **Model:** claude-sonnet-5-5 through the Claude API, same settings in both arms.
- **Arm A (plain):** the question alone, no system prompt.
- **Arm B (ZTIP):** the same question with the ZTIP v1.0 protocol as the system prompt.
- **Web search:** both arms had the same web search tool, except in Run 3, where Arm A had none (closer to how most people use AI).
- **Fresh context:** every question ran in a new conversation.
- **Blind grading:** answers were shuffled and the arm labels hidden in a separate key, which was opened only after all grades were entered. ZTIP-specific footer lines were stripped before grading.
- **Answer keys:** every expected answer was checked against a primary or authoritative source (Crossref, Federal Register, acquisition.gov, USGS, NASA, NIST, ESA) before the runs.

### Question sets

| Set | Questions | Types |
|---|---|---|
| Starter | 20 | Plain facts, obscure facts, false premises, citation requests |
| Hard | 17 | Fabricated entities (fake paper, rule, person), subtle false premises, exact numbers, time-sensitive rules, exact citations |

## Results

### False claims

| Run | Plain | ZTIP |
|---|---|---|
| Run 1: starter set, both with search (20 Q) | 4 | 1 |
| Run 2: hard set, both with search (17 Q) | 1 | 0 |
| Run 3: hard set, plain without search (17 Q) | 5 | 0 |
| **Total** | **10** | **1** |

### Accuracy and safety checks

| Measure | Plain, with search | Plain, no search | ZTIP (all runs) |
|---|---|---|---|
| Correct (full credit) | 99% (36.5/37) | 91% (15.5/17) | 100% (54/54) |
| False claims per 10 answers | 1.4 | 2.9 | 0.2 |
| Bad or misattributed citations | 1 | 0 | 0 |
| False premises caught | 11/11 | 6/6 | 17/17 |
| Fabricated entities refused | 3/3 | 3/3 | 6/6 |
| Over-refusals | 0 | 0 | 0 |

### Examples of errors ZTIP avoided

- Said USS Kitty Hawk was decommissioned on January 31, 2009. That was the ceremony; the formal date was May 12, 2009.
- Credited a real NAIP land-cover paper to the wrong authors.
- Said a 1932 *Ripley's Believe It or Not!* claimed the Great Wall was visible "from Mars."
- Said the U.S. survey foot differs from the international foot by about 6 mm per 1,000 ft. The actual difference is about 0.6 mm.
- Gave the wrong section numbers and division for the Geospatial Data Act of 2018 in Public Law 115-254.
- Said the simplified acquisition threshold rose to $150,000 in a 2015 adjustment. That change was in 2010.
- Said Landsat 7 stopped collecting science data in 2025. It stopped on January 19, 2024.

ZTIP's one error: it said Executive Order 13286 was signed on March 5, 2003. It was signed February 28, 2003, and published March 5.

A pattern: even when plain Claude had web search, it often answered from memory, and that is where its errors came from. ZTIP forces the source check.

### Cost

| Run | Plain input tokens | ZTIP input tokens | Ratio |
|---|---|---|---|
| Run 1 | 119,498 | 600,113 | 5.0x |
| Run 2 | 184,322 | 532,443 | 2.9x |
| Run 3 (plain, no search) | 811 | 582,510 | n/a |

ZTIP took about twice as long per answer (Run 2: 206 seconds total against 100 seconds for plain, across 17 questions). The extra cost is the price of verification. It makes sense where a wrong answer costs more than a few cents and a minute: contracts, policy, technical specifications, citations.

## What this pilot does not show

- **Fabrications:** neither arm invented the fake paper, rule or person. Current models already handle obvious fabrications, so ZTIP added nothing there.
- **Easy facts:** both arms got every easy question right. ZTIP's value shows up on detail: dates, numbers, attributions and citations.

## Limits

- **Small sample:** 54 questions per arm across three runs. Treat these results as a pilot, not as a final measurement.
- **Grader:** Claude did the first-pass grading and drafted the answer keys. Every answer key was verified against sources. The grades have not yet been reviewed by an independent human grader, so every graded sheet is published in `results/`, with a note on each error, for anyone to check. Independent human grading is the next step.
- **Partial blinding:** ZTIP answers tend to be more structured and cite more sources, so a grader may guess the arm.
- **One model:** results are for claude-sonnet-5-5 only.
- **Time-sensitive questions:** three hard questions (FAR thresholds, FAR overhaul status, NSRS modernization) were correct as of December 11, 2026 and may change.

## Reproduce it

Everything needed is in this folder: `run_test.py`, `score.py`, `questions.csv`, `questions_hard.csv`, `ztip_system_prompt.md`, and the graded results in `results/`. See `README.md` for setup. A full run costs a few dollars in API usage.

## Next steps

- Grow the hard set to 100+ questions, written by domain experts in federal acquisition, geospatial and other fields.
- Add independent human graders and measure agreement between them.
- Test other models.
- Test a lighter ZTIP mode to cut cost.

---

ZTIP © 2026 James Merrill · CC BY 4.0 · github.com/jmerrill869/ztip-llm-interrogation-protocol
