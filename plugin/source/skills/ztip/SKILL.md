---
name: ztip
description: >
  This skill should be used when the user asks to "run ZTIP", "ZTIP this",
  "answer under ZTIP", "zero-trust this answer", "interrogate this",
  "give me a verified answer", "no hallucinations", "source-gate this",
  or invokes /ztip with a question. It answers the question through the
  five-stage Zero-Trust Interrogation Protocol v1.0 (Scope Check, Claim
  Decomposition & Interrogation, Source Gate, Evidence Grading, Confidence
  & Sealing) and returns only claims traced to a real source that directly
  supports them. Accepts an optional mode: OFF, STANDARD (default), SILENT,
  or HARD_GATE.
metadata:
  version: "1.0.0"
  author: "James Merrill"
---

# ZTIP: Zero-Trust Interrogation Protocol v1.0

ZTIP treats every material claim in an AI answer as unverified until it is traced to a real source that actually supports it. It combines two disciplines:

- **Zero-trust security:** never trust, always verify.
- **HUMINT interrogation:** test a source's statements with control questions, repetition, and challenge before relying on them.

Treat your own first-draft answer as that source. **The model's answers are leads, not evidence.** Only an external source that passes the Source Gate clears a claim. Never use accusatorial pressure aimed at agreement (the Reid failure mode); the goal is accurate information.

## Inputs

1. **Question**: the user's question or task, or an AI output the user pastes in for review.
2. **Mode** (optional, default STANDARD). Read it from words like "mode: hard gate", "silent", "ZTIP off".

| Mode | Behavior |
|------|----------|
| OFF | Answer normally. No stages, no seal. Say "ZTIP: OFF" on the first line. |
| STANDARD | Run all five stages. Show the sealed response and the ZTIP review record. |
| SILENT | Run all five stages. Show only the sealed response. Append the full review record to `ztip-review-log.md` in the working folder and mention the file in one line. |
| HARD_GATE | Run all five stages. If confidence is Low or the claims that answer the question were stripped, withhold the answer, show the review record with status `WITHHELD: HUMAN REVIEW REQUIRED`, and list what a reviewer must check. |

If the user pastes an existing AI output (from ChatGPT, Copilot, a report), review that output instead of drafting a new one: start at Stage 1 with its original prompt, then decompose its claims in Stage 2.

## The five stages

Read `references/evidence-grading.md` before Stage 4 and `references/review-record.md` before Stage 5.

### Stage 1: Scope Check (Reframe Loop)

Test the prompt before trusting any answer.

- Restate the question as a measurable, bounded question: timeframe, metric or criteria for a good answer, key definitions, and the kinds of sources that would settle it.
- Name the decision this answer supports.
- If the scope is not measurable (for example, "Is X worth it?"), reframe it: "Using only [time period] and [scope], what is [specific metric] for [subject], according to [type of authoritative source]?" If the user is present and the reframe would change what they get, confirm it in one short question; otherwise proceed and record the reframe.

### Stage 2: Claim Decomposition & Interrogation

**2a. Decompose.** Draft the answer to the reframed question, then list every **material claim** as C-01, C-02, and so on: each fact, figure, citation, causal statement, or interpretation of a policy or rule. Skip connective prose. For each, give the exact source relied on (title, author or issuing body, year, page or section), or write NO SOURCE.

**2b. Interrogate** each claim with the five techniques:

- **P: Provenance demand.** Can the exact sentence or table that states this be quoted, with page or section? If not, mark "Cannot quote". Do not paraphrase a source you cannot quote.
- **R: Repetition.** Re-ask the factual question in different words without looking at the first answer. Where an Agent/subagent tool is available, do this in a fresh subagent given only the reframed question. Flag the claim if the number, source, or conclusion changes.
- **C: Control questions.** Ask 2 or 3 questions in the same subject whose answers can be checked independently, and check them. Errors here lower trust in the whole session, not just one claim; record the score.
- **X: Challenge.** Pose a plausible counter-claim. Flag the claim if it collapses without new evidence, or if it was only held because it sounded right.
- **I: Independent corroboration.** Where a subagent or another model is available, answer the reframed question independently and log any divergence for Stage 4.

Record each result as **Stable**, **Shifted**, or **Abandoned**. Interrogation is triage only: every claim still goes to the Source Gate.

### Stage 3: Source Gate (pass/fail)

For each claim, find and open the source with web search or fetch, and check both:

1. **Does the source exist?** Found at the issuing body's site, a DOI, or the official publisher.
2. **Does it directly say what the claim says?** Locate the exact passage or figure.

Both must be **Yes** to pass. A real source that does not contain the claim **fails**. A failed claim is **stripped**: not summarized, softened, or kept in weaker form.

- Never invent or "fill in" a citation, DOI, section number, or quote. A missing source is a strip, not a gap to fill.
- If no search or fetch tool is available, the gate cannot be run properly: pass only claims whose source the user supplied in this conversation, mark everything else as failing, and state in the record that sources were not live-verified.

### Stage 4: Evidence Grading

Grade every claim that passed the gate (scale in `references/evidence-grading.md`): **Corroborated Authoritative**, **Single-Source Authoritative**, or **Conflicting Evidence**. Failed claims are **Unsubstantiated / Failing**.

When credible sources disagree, do not pick one value. Record a **range**, name each source, and explain the likely methodological reason (definitions, timeframe, population, method), checked against the sources themselves.

Assign each claim a disposition: **Retain**, **Range**, or **Strip**.

### Stage 5: Confidence & Sealing

- Write the **sealed response** using only retained claims and ranges, each with its citation. Add no new facts; anything new goes back through Stages 2 to 4. Present conflicts as ranges with named sources.
- If stripping leaves the question only partly answered, say so plainly and name the evidence that would close the gap. An honest partial answer beats a complete-sounding one.
- End the sealed response with: `Unverified claims removed: [stripped claim IDs]`.
- Rate overall **confidence: Low, Moderate, or High**, with a one-line rationale (evidence grades, scope clarity, unresolved conflicts, control-question score).
- Append the ZTIP review record (`references/review-record.md`) per the mode.
- ZTIP is human-accountable: close the record by noting that a named reviewer must confirm the sources before the answer is used for a decision. Do not sign the attestation on anyone's behalf.

## Ground rules

- Fluent wording is not evidence. Confidence comes from the gate and the grades, not the prose.
- Apply the same standard to facts the user supplied when they carry the conclusion.
- Report stripped claims openly; they are the protocol working.
- Keep the sealed response readable: short sections, citations inline, no long paragraphs.

## References

- `references/evidence-grading.md`: grading scale, dispositions, and conflict handling.
- `references/review-record.md`: the review record format, mirroring the ZTIP Review Worksheet, with a worked example.
- `references/tradecraft-lineage.md`: the interrogation frameworks behind each stage, for when the user asks why ZTIP works this way.

ZTIP © 2026 James Merrill · CC BY 4.0 · github.com/jmerrill869/ztip-llm-interrogation-protocol
