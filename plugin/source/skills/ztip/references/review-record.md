# James Merrill's Zero-Trust Interrogation Protocol (ZTIP) Review Record

The review record mirrors James Merrill's Zero-Trust Interrogation Protocol (ZTIP) Review Worksheet. Append it after the sealed response in STANDARD and HARD_GATE modes. In SILENT mode, write it to `ztip-review-log.md` under a dated heading instead.

## Format

```
═══════════════ James Merrill's Zero-Trust Interrogation Protocol (ZTIP) REVIEW RECORD ═══════════════
Protocol:         James Merrill's Zero-Trust Interrogation Protocol (ZTIP) v1.2.1
Mode:             STANDARD | SILENT | HARD_GATE
Decision supported: <what someone will do with this answer>
Original prompt:  <as given>
Reframed prompt:  <bounded, measurable version> (or: scope already measurable)

Stage 2 — Break Down & Interrogate
  Claims decomposed:     <n>
  Stable / Shifted / Abandoned: <n> / <n> / <n>
  Control questions:     <correct> of <asked> correct

Stage 3–4 — Gate & Grades
  C-01  Pass  A1  Corroborated    Retain
  C-02  Pass  B2 / A3  Conflicting  Range
  C-03  Fail  —   Failing         Strip  (source does not contain the figure)

Stage 5 — Confidence & Sealing
  Stripped:      C-03
  Confidence:    Low | Moderate | High — <one-line rationale>
  Sources live-verified: YES | NO (no search tool available)
  Status:        SEALED | WITHHELD: HUMAN REVIEW REQUIRED
  Reviewer attestation: PENDING — a named reviewer must confirm the sources before use

Stage 6 — Evaluate
  Outcome:       PENDING | HELD | PARTLY HELD | FAILED
  Check back:    <date>
  Notes:         <which retained claims proved right or wrong; any stripped claim later proved true>
═══════════════════════════════════════════════════
```

Keep each claim line short: ID, gate result, code (source letter + credibility number), grade, disposition, and a reason only for strips and ranges.

## Worked example (abbreviated, illustrative format only; re-verify before relying on it)

**Original prompt:** "Is it worth bidding on federal contracts if I'm not in SAM?"

**Reframed:** "Under the current FAR, must an offeror be registered in SAM when submitting an offer, and which section says so?"

**Sealed response**

- Offerors must be registered in SAM at the time an offer is submitted (FAR 4.1102(a), acquisition.gov).
- So registration needs to be finished before a bid goes in, not after award.

Unverified claims removed: C-03

```
═══════════════ James Merrill's Zero-Trust Interrogation Protocol (ZTIP) REVIEW RECORD ═══════════════
Protocol:         James Merrill's Zero-Trust Interrogation Protocol (ZTIP) v1.2.1
Mode:             STANDARD
Decision supported: whether to register in SAM before bidding
Reframed prompt:  SAM registration timing requirement in the current FAR
Stage 2 — Claims decomposed: 3 · Stable/Shifted/Abandoned: 2/1/0 · Control: 2 of 2
Stage 3–4:
  C-01  Pass  A2  Single source  Retain
  C-02  Pass  A2  Single source  Retain (derived directly from C-01)
  C-03  Fail  —   Failing        Strip (registration processing time: no authoritative source found)
Stage 5:  Confidence: Moderate — single authoritative source, scope clear
          Sources live-verified: YES · Status: SEALED
          Reviewer attestation: PENDING
Stage 6:  Outcome: PENDING · Check back: after the bid decision
═══════════════════════════════════════════════════
```

Note how the processing-time claim was stripped instead of guessed.
