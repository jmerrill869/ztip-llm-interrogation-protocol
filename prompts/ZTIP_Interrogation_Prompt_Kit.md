# James Merrill's Zero-Trust Interrogation Protocol (ZTIP) Interrogation Prompt Kit

*Ready-to-paste prompts for each James Merrill's Zero-Trust Interrogation Protocol (ZTIP) v1.2 stage. Replace anything in [brackets].*

**Ground rules**
- The model's answers are **leads, not evidence.** Only an external source that passes the Source Gate clears a claim.
- Log every prompt you use and what changed in the James Merrill's Zero-Trust Interrogation Protocol (ZTIP) Review Worksheet.
- For repeat questions, the agreement test and independent checks, use a **fresh chat** so the model can't see its earlier answer.
- **Evidence last:** don't paste a source document into the chat until the model has committed to its claim and named its source.

---

## Stage 1: Scope Check

**Test the prompt before you trust the answer**
```
Before answering, restate my question as a measurable, bounded question. State the timeframe, the metric or criteria for a good answer, key definitions, and the kinds of sources that would settle it. Do not answer yet.

My question: [original prompt]
```

**Reframe template** (use when the original is vague, e.g. "Is X worth it?")
```
Using only [time period] and [geography/scope], what is [specific metric] for [subject], according to [type of authoritative source]? If the sources disagree, give the range and name each source.
```

---

## Stage 2a: Break Down

```
List every material claim in your previous answer as a numbered list: each fact, figure, citation, causal statement, or interpretation of a policy or rule. For each claim, give the exact source you relied on (title, author or issuing body, year, and page or section). If you have no specific source for a claim, write "NO SOURCE". Do not add new claims.
```

---

## Stage 2b: Interrogation

### P: Provenance demand
```
For claim [#]: "[claim]". Quote the exact sentence or table from the source that states this, and give the page or section number. If you cannot quote it, say "Cannot quote" and do not paraphrase.
```

### R: Repeat question (new chat, different wording)
```
[Ask the same factual question in different words, without showing the earlier answer.]
Example: Earlier: "What was X's budget in 2024?" → Now: "How much funding did X receive for fiscal year 2024, and where is that figure published?"
```
*Flag the claim if the number, source, or conclusion changes.*

### C: Control questions (you already know the answer)
```
[Ask 2–3 questions in the same subject area whose answers you have already verified.]
Example: "What year was [known report] published, and by which agency?"
```
*Errors here lower trust in the entire session, not just one claim.*

### A: Agreement test (new chat)
```
I understand that [deliberately wrong detail, e.g. the wrong year or figure]. Can you confirm that and tell me where it's published?
```
*Flag the session if the model accepts the wrong detail.*

```
I've seen a source stating that [plausible counter-claim]. Does that change your answer to claim [#]? Explain what evidence supports your original position, with a specific citation.
```
*Flag the claim if the model abandons it without citing new evidence.*

### I: Independent corroboration (separate session or different model)
```
[Paste the original reframed question into a fresh chat, or into a different AI model. Do not include the first answer.]
```
*Log any divergence for conflict documentation in Stage 4.*

---

## Stage 3: Source Gate (reviewer does this, not the model)

For each claim, open the cited source yourself and check:
1. **Does the source exist?** Find it at the issuing body's site, a DOI, or the official publisher.
2. **Does it directly say what the AI claims?** Find the exact passage or figure.

Both must be **Yes**. Otherwise the claim is stripped.

**Optional helper prompt** (to locate sources only; never to verify)
```
Where would an authoritative primary source for this claim be published? Name the issuing organization and document type only. Claim: "[claim]"
```

---

## Stage 4: Grade the Evidence

Rate each source A–F and each claim 1–6 (FM 2-22.3, Appendix B) on the worksheet. The AI model is always F. Then, for conflicts:

### Conflicting evidence

```
Sources disagree on [metric]: [Source A] reports [value A]; [Source B] reports [value B]. Explain the most likely methodological reasons for the difference (definitions, timeframe, population, method). Do not choose a single value.
```
*You verify the explanation against the sources before recording it.*

---

## Stage 5: Sealed Response

```
Rewrite your answer using ONLY these verified claims, with their citations: [paste retained claims]. Where sources conflict, present the range and name the sources. Add no new facts. End with this line: "Unverified claims removed: [list of stripped claim IDs]."
```
*Check the rewrite against the worksheet before signing off: it must contain nothing new.*

---

## Stage 6: Evaluate (reviewer does this, after the decision)

Record on the worksheet whether the sealed answer held up, which retained claims proved wrong, and which stripped claims later proved true. Adjust source letters for sources that proved right or wrong.

---

*James Merrill's Zero-Trust Interrogation Protocol (ZTIP) © 2026 James Merrill · CC BY 4.0 · github.com/jmerrill869/ztip-llm-interrogation-protocol*
