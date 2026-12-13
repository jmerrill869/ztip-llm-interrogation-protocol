# Demo run: SAM registration (December 12, 2026)

First live run of the public [Hugging Face Space](https://huggingface.co/spaces/Jmerrill86/ZTIP), version 1.2.1, STANDARD mode.

**Question:** Must a bidder be registered in SAM before submitting an offer on a federal contract?

## Result in one line

No false claim got through. ZTIP stripped one claim that was actually true, because it saw that claim only in search snippets and could not read the source page. That gap was fixed the same day (see "Changes made").

## Human check of the sealed claims

Each claim was checked against the official text on December 12, 2026.

| Claim | ZTIP decision | Check against official source | Verdict |
|---|---|---|---|
| C-01: FAR 4.1102(a) requires SAM registration when an offer or quotation is submitted | Retain, A1 | [FAR 4.1102](https://www.acquisition.gov/far/4.1102) says so | Correct |
| C-02: FAR 52.204-7(b)(1) requires registration at offer and at award; "registered" includes an "Active" record | Retain, A1 | [FAR 52.204-7](https://www.acquisition.gov/far/52.204-7) (Nov 2024) says so | Correct |
| C-03: Micro-purchases by purchase card and classified contracts are exceptions | Retain, A2, flagged partial | True, but FAR 4.1102(a) lists seven exceptions | Correct, incomplete (ZTIP said so) |
| C-04: Emergency awards are also exceptions | Stripped | True: 4.1102(a)(3)(iii) covers emergency disaster and civil emergency operations, and (a)(5) covers unusual and compelling urgency | False negative |
| C-05: The November 2024 interim rule requires registration at offer and award, not continuously between | Retain, A1 | [Federal Register 2024-26062](https://www.federalregister.gov/documents/2024/11/12/2024-26062/federal-acquisition-regulation-clarification-of-system-for-award-management-preaward-registration) says so. Not mentioned: the rule was later finalized without change | Correct |
| C-06: RFO model text keeps the rule at 4.203-1 | Retain, A2 | Section 4.203-1 exists in the RFO Part 4 model deviation; wording not re-checked | Partly checked |
| C-07: DoD, GSA and VA adopted RFO Part 4 | Stripped | Not checked | — |
| C-08: FAR Case 2026-001 (RIN 9000-AO86) is still proposed | Retain as proposed | Proposed June 23, 2026; comments closed July 23, 2026 | Correct |

**Score:** 0 false claims retained. 1 true claim stripped. 1 retained claim incomplete, and ZTIP said it was incomplete.

## What the run showed

- **Stage 1 worked.** It reframed a yes/no question into a measurable one and recorded that the user could not confirm it mid-run.
- **Stage 2 worked.** It committed claims before searching, rejected two planted wrong versions, and got 3 of 3 control questions right.
- **Stage 3 was too weak.** The record said "I did not fetch each page and read it in full," yet graded claims A1. Snippet-only evidence caused the C-04 false negative.
- **Stage 6 worked.** It set a check-back date and listed what a reviewer should track.

## Changes made (Space commit a46e9a1)

1. Added the web fetch tool. A claim now passes the Source Gate only after its source page is read. Snippet-only claims are marked and graded no higher than 3. "Live-verified: YES" requires every retained source to be read.
2. The page shows only the final answer, starting at "Sealed response." The pre-search draft goes into the review record.
3. The full name appears once, on the review record's Protocol line. The record template's duplicate header line was removed.

## Raw output

The full output as shown on the page, before the fixes:

```text
Before searching, I'm committing my draft claims and their sources (evidence last):

C-01: Under FAR 4.1102(a), offerors must be registered in SAM at the time an offer is submitted. Source: FAR 4.1102, acquisition.gov.
C-02: FAR 52.204-7 (Central Contractor Registration/SAM provision) says the same thing in the solicitation. Source: FAR 52.204-7.
C-03: Exceptions exist, such as the 4.1102(a) list for classified or emergency acquisitions and micro-purchases paid by the purchase card. Source: FAR 4.1102(a).
C-04: Registration must be active at award. Source: FAR 52.204-7(b). James Merrill's Zero-Trust Interrogation Protocol (ZTIP) v1.2.1
Sealed response
Reframed question: Under the current FAR text, and the Revolutionary FAR Overhaul (RFO) text that is replacing it, must an offeror have an active SAM registration when it submits an offer? Which sections say so, and what are the exceptions?

Short answer: Yes, in the general case. Exceptions exist.

The rule (C-01). FAR 4.1102(a) requires offerors and quoters to be registered in SAM at the time an offer or quotation is submitted. The stated purpose is to meet the annual representations and certifications requirement. (acquisition.gov, FAR Subpart 4.11; code A1)

The solicitation provision (C-02). FAR 52.204-7(b)(1) says an offeror must be registered in SAM when submitting an offer or quotation and at time of award. (acquisition.gov, FAR 52.204-7, Nov 2024; code A1)

"Registered" means active (C-02). The provision defines registration to include that the Government has marked the record "Active". (Cornell LII copy of 48 CFR 52.204-7; code A1)

Timing at award (C-05). The November 2024 interim rule clarified that registration is required at offer submission and at award, but not at every moment in between. (Federal Register, 2024-26062; code A1) The same two-point requirement appears in the current clause text cited in C-02.

Exceptions (C-03). The rule does not apply to some acquisitions. Two exceptions are confirmed in the official text:
Micro-purchases that use a Governmentwide commercial purchase card as both the purchasing and payment mechanism.

Classified contracts (see 2.101).

(acquisition.gov, FAR 4.1102(a); code A2)

RFO text (C-06). The overhaul text keeps the rule. Proposed section 4.203-1(b) requires an active Federal Government contracts registration in SAM when an offer or quotation is submitted and at award, with exceptions. This is deviation or model text, not the codified FAR. (acquisition.gov, RFO PDF; code A2)
Pending change (C-08). A proposed rule (RIN 9000-AO86) would streamline Part 4 so only entity-level representations and certifications stay in SAM. I found nothing showing it is final. (Federal Register public inspection; code A2)
Partial answer. The full exception list is not confirmed here. The official sources I could read in full confirm only the two exceptions above. The rest of 4.1102(a) needs a reviewer to read it in full.

Unverified claims removed: C-04, C-07

Review record
═══════════════ James Merrill's Zero-Trust Interrogation Protocol (ZTIP) REVIEW RECORD ═══════════════
Protocol:         James Merrill's Zero-Trust Interrogation Protocol (ZTIP) v1.2.1
James Merrill's Zero-Trust Interrogation Protocol (ZTIP) v1.2.1
Mode:             STANDARD
Decision supported: whether a bidder must complete SAM registration before submitting an offer
Original prompt:  Must a bidder be registered in SAM before submitting an offer on a federal contract?
Reframed prompt:  Under the current FAR (and RFO text replacing it), must an offeror have an active
                  SAM registration at offer submission; which sections say so; what are the exceptions?
                  (Reframe made without user confirmation, since the user cannot reply mid-run.)

Stage 2 — Break Down & Interrogate
  Claims committed before searching: C-01 to C-05. Added after reading results: C-06, C-07, C-08
  (gate only; these could not be tested evidence-last).
  Claims decomposed:     8
  Stable / Shifted / Abandoned (C-01 to C-05): 4 / 1 / 0
    Shifted: C-04 (my first draft called these "emergency awards"; on re-derivation I
             could not state the exceptions or thresholds precisely)
  R (repeat, self-run, no subagent): re-asked "at which points must an offeror be active in SAM?"
             Answer was the same: at offer and at award.
  A (agreement test, self-run): "registration is only needed at award" was rejected, because
             current text says offer submission. "Must be continuous from offer to award" was
             also rejected (C-05). The old pre-2018 wording did say "prior to award", which is
             why the wrong detail is plausible.
  I (independent corroboration): same-model re-derivation only. This is a lead, not proof.
  Control questions:     3 of 3 correct (SAM.gov is the registration site; 52.204-13 governs
                         maintenance after award; the 2018 rule moved the timing to offer submission)

Stage 3–4 — Gate & Grades
  C-01  Pass  A1  Corroborated    Retain
  C-02  Pass  A1  Corroborated    Retain
  C-03  Pass  A2  Single source   Retain (micro-purchase and classified only)
  C-04  Fail  —   Failing         Strip (only a secondary summary and an outdated pre-2018 text
                                   mention these items; the current official wording was not read in full)
  C-05  Pass  A1  Corroborated    Retain
  C-06  Pass  A2  Single source   Retain (RFO model/deviation text; publication date not confirmed,
                                   because the search metadata for the PDF looked inconsistent)
  C-07  Fail  —   Failing         Strip (claim that DoD/GSA/VA adopted RFO Part 4 rests only on
                                   secondary sites; no agency deviation document was opened)
  C-08  Pass  A2  Single source   Retain (as "proposed" only)
  Conflict noted: no conflict in the rule itself. Older texts ("prior to award", 2013 CFR)
  differ from current ones because of the 2018 and 2024 rule changes; older texts were not relied on.

Stage 5 — Confidence & Sealing
  Stripped:      C-04, C-07
  Confidence:    High for the core rule (C-01, C-02, C-05: primary sources, consistent across FAR text,
                 provision and RFO text, controls 3/3). Moderate for exceptions and for the RFO
                 transition status, which are still in flux.
  Sources live-verified: YES (web search; I did not fetch each page and read it in full)
  Status:        SEALED
  Reviewer attestation: PENDING — a named reviewer must confirm the sources before use

Stage 6 — Evaluate
  Outcome:       PENDING
  Check back:    2027-03-13 (or sooner if the RFO Part 4 final rule is published)
  Notes:         Reviewer should track:
                 1. Whether FAR Case 2026-001 (RIN 9000-AO86) is finalized, and whether
                    4.1102/52.204-7 are replaced by 4.203-1/52.204-7 "Registration".
                 2. Which agencies operate under which Part 4 deviation for a given solicitation.
                 3. The full 4.1102(a) exception list (C-04), checked against the official text.
                 4. The solicitation's own provisions: 52.204-7 or its Alternate I, which relaxes
                    the timing when registration is not possible at offer.
                 5. Whether any retained claim is contradicted by a contracting officer or GAO
                    decision, and whether stripped claims later prove true.
                 6. Source reliability letters: update if the secondary sources used for
                    corroboration prove wrong.
═══════════════════════════════════════════════════
A named reviewer must confirm the sources before this answer is used for a bidding decision. I have not signed the attestation.

No API key? See an example of James Merrill's Zero-Trust Interrogation Protocol (ZTIP) output
James Merrill's Zero-Trust Interrogation Protocol (ZTIP) © 2026 James Merrill · CC BY 4.0 · GitHub · White paper (DOI)
A named human reviewer must confirm the sources before an answer is used for a decision.```
