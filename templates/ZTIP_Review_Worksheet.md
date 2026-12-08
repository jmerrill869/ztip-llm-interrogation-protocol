# ZTIP Review Worksheet

*Zero-Trust Interrogation Protocol v1.0. Complete one worksheet per AI output under review.*

---

## Stage 1: Scope Check (Reframe Loop)

| Field | Entry |
|---|---|
| Review ID / Date | ZTIP-___ / YYYY-MM-DD |
| Accountable Reviewer | Name, role |
| AI System / Model | Model name, version, any retrieval or grounding used |
| Decision this output supports | What will someone do with this answer? |
| Original Prompt | Paste the exact prompt |
| Is the scope measurable? | ☐ Yes, proceed ☐ No, reframe below |
| Reframed Prompt | Explicit boundaries: timeframe, metrics, definitions, sources in scope |
| Output regenerated? | ☐ N/A ☐ Yes |

---

## Stage 2: Claim Decomposition & Interrogation

List every **material claim**: facts, figures, citations, causal links, policy interpretations. Skip connective prose.

Interrogation codes: **P** = provenance demand · **R** = repetition · **C** = control question · **X** = challenge · **I** = independent session/model

| Claim ID | Material Claim (verbatim) | Cited Source | Techniques Used | Interrogation Result | Flag? |
|---|---|---|---|---|---|
| C-01 | | | P / R / C / X / I | Stable / Shifted / Abandoned | ☐ |
| C-02 | | | | | ☐ |
| C-03 | | | | | ☐ |
| C-04 | | | | | ☐ |
| C-05 | | | | | ☐ |

**Control questions asked this session:** ___ correct / ___ asked

> Interrogation is triage only. A model's answers are never evidence. Every claim still goes to the Source Gate.

---

## Stages 3 & 4: Source Gate & Evidence Grading

| Claim ID | Source Checked (title, page/section, link) | 1. Exists? | 2. Substantiates? | Gate | Evidence Grade | Disposition |
|---|---|---|---|---|---|---|
| C-01 | | ☐ Y ☐ N | ☐ Y ☐ N | Pass / Fail | | Retain / Range / Strip |
| C-02 | | ☐ Y ☐ N | ☐ Y ☐ N | Pass / Fail | | Retain / Range / Strip |
| C-03 | | ☐ Y ☐ N | ☐ Y ☐ N | Pass / Fail | | Retain / Range / Strip |
| C-04 | | ☐ Y ☐ N | ☐ Y ☐ N | Pass / Fail | | Retain / Range / Strip |
| C-05 | | ☐ Y ☐ N | ☐ Y ☐ N | Pass / Fail | | Retain / Range / Strip |

**Evidence grades:** Corroborated Authoritative · Single-Source Authoritative · Conflicting Evidence · Unsubstantiated / Failing

**Rule:** both checks must be Yes to pass. A real source that doesn't contain the claim **fails**.

### Conflicting Evidence (complete when credible sources disagree)

| Claim ID | Metric / Finding | Source A (value + citation) | Source B (value + citation) | Documented Range & Explanation |
|---|---|---|---|---|
| | | | | |

---

## Stage 5: Confidence & Sealing

| Field | Entry |
|---|---|
| Stripped claims | Claim IDs and one-line reason each |
| Confidence | ☐ Low ☐ Moderate ☐ High |
| Confidence rationale | Evidence grades, scope clarity, unresolved conflicts |
| Sealed Response | Final verified text cleared for use |

**Reviewer attestation:** I confirm that every material claim retained in the sealed response has been traced to an authoritative source that directly supports it, and that unsubstantiated claims have been removed.

Signature: ______________________ Date: ____________

---

*ZTIP © 2026 James Merrill · CC BY 4.0 · github.com/jmerrill869/ztip-llm-interrogation-protocol*
