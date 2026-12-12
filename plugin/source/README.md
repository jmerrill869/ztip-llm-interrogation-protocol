# James Merrill's Zero-Trust Interrogation Protocol (ZTIP) Plugin v1.2.1

James Merrill's Zero-Trust Interrogation Protocol (ZTIP), created by James Merrill. Every material claim in an AI answer stays unverified until it is traced to a real source that directly supports it.

Manuscript and pilot: DOI 10.5281/zenodo.25026656 (all versions) · Repo: https://github.com/jmerrill869/ztip-llm-interrogation-protocol · License: CC BY 4.0

## What's in this bundle

- `ztip.plugin` — installable Claude plugin. Open the file in the Claude app and accept the plugin.
- `claude-plugin/` — the plugin source (skill, references, plugin.json).
- `muse-skill/ztip/` — the same protocol as a Muse custom skill. Copy the `ztip` folder into `~/workspace/custom-skills/`.

## Use

Ask a question and say "run James Merrill's Zero-Trust Interrogation Protocol (ZTIP)", or type `/ztip` and your question. You can also paste an answer from another AI and ask for it to be James Merrill's Zero-Trust Interrogation Protocol (ZTIP)'d.

Modes (STANDARD is the default):

- **STANDARD:** sealed response plus the full review record
- **SILENT:** sealed response only; the record goes to a review log
- **HARD_GATE:** withholds the answer if confidence is low or the key claims are stripped, and lists what a human must check
- **OFF:** normal answer, no protocol

## The six stages

1. **Scope Check (Reframe Loop):** turn the prompt into a measurable, bounded question.
2. **Break Down & Interrogate:** list every material claim, commit to it before looking at evidence, test it with provenance, repeat, control, agreement, and independent-corroboration techniques.
3. **Source Gate:** pass/fail. The source must exist and directly support the claim.
4. **Grade the Evidence:** rate each source A-F and each claim 1-6 (U.S. Army FM 2-22.3, Appendix B); record conflicting sources as ranges.
5. **Confidence & Sealing:** strip failed claims, rate confidence, produce a sealed response with a review record.
6. **Evaluate:** log whether the answer held up, to calibrate grades and source ratings over time.

## Pilot results, with limits

A December 2026 pilot tested James Merrill's Zero-Trust Interrogation Protocol (ZTIP) v1.0 (five stages) against plain Claude on 37 unique questions, 54 answers per arm. James Merrill's Zero-Trust Interrogation Protocol (ZTIP) produced 1 minor false claim; plain Claude produced 10. Limits: small sample, one model, Claude graded its own output, no independent human grader yet, partial blinding. Pilot, not proof. Full results, code, and raw data are in the repo under `evaluation/pilot-2026-12/`.

## Accountability

James Merrill's Zero-Trust Interrogation Protocol (ZTIP) is human-accountable: the plugin does the review work, but a named reviewer still confirms the sources before an answer is used for a decision. Works best with web search on, so sources are checked live.
