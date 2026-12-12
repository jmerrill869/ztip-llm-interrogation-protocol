# Grade the Evidence (Stage 4)

Grade only claims that passed the Source Gate in Stage 3. Claims that failed are already Failing and are stripped.

James Merrill's Zero-Trust Interrogation Protocol (ZTIP) v1.2 uses the two rating scales of U.S. Army FM 2-22.3, *Human Intelligence Collector Operations* (2006), Appendix B. The letter rates each outside source; the number rates the claim. Write them together as a code, such as **B2**.

## Source reliability (A–F)

| Code | Label | Meaning (FM 2-22.3, Table B-1) |
|---|---|---|
| A | Reliable | No doubt of authenticity, trustworthiness or competency; history of complete reliability |
| B | Usually reliable | Minor doubt; history of valid information most of the time |
| C | Fairly reliable | Doubt, but has provided valid information in the past |
| D | Not usually reliable | Significant doubt, but has provided valid information in the past |
| E | Unreliable | Lacking authenticity, trustworthiness and competency; history of invalid information |
| F | Cannot be judged | No basis exists for evaluating the reliability of the source |

The AI model under review is always **F**. F means no track record, not a bad one, but a claim can never rest on an F source alone.

Practical guide: issuing agencies, official publishers, statutes and standards, and peer-reviewed papers are usually A or B. Reputable news and professional summaries are usually B or C. Blogs, forums and AI-generated pages are D–F and serve only as leads to a primary source.

## Information credibility (1–6)

| Code | Label | Meaning (FM 2-22.3, Table B-2) |
|---|---|---|
| 1 | Confirmed | Confirmed by other independent sources; logical; consistent with other information |
| 2 | Probably true | Not confirmed; logical; consistent with other information |
| 3 | Possibly true | Not confirmed; reasonably logical; agrees with some other information |
| 4 | Doubtfully true | Not confirmed; possible but not logical; no other information |
| 5 | Improbable | Not confirmed; not logical; contradicted by other information |
| 6 | Cannot be judged | No basis exists for evaluating the validity of the information |

## Grade and disposition

| Grade | Credibility | Disposition |
|-------|---------|-------------|
| **Corroborated** | 1 | Retain |
| **Single source** | 2 or 3 | Retain (note single source) |
| **Conflicting** | each source coded | Range |
| **Failing** | 4–6, or failed the Source Gate | Strip |

A 6 means a claim cannot be judged, not that it is false. James Merrill's Zero-Trust Interrogation Protocol (ZTIP) still strips it, because a decision cannot rest on it.

## Conflicting evidence

When sources disagree:

1. Record each value with its citation and code (Source A, Source B).
2. Explain the most likely methodological reason: definitions, timeframe, population, or method.
3. Verify that explanation against the sources before recording it.
4. Present the range in the sealed response. Do not choose a single value.

## Edge cases

- **Time-sensitive facts** (officeholders, prices, rules in force, latest versions): the source must be current. Verify with a live search.
- **Numbers**: pass only if the source states that number, or the inputs to a calculation shown in the answer.
- **User-supplied documents**: count as a source for what the document says, cited by title and page or section. They do not prove the document itself is correct.
- **"Obvious" facts**: still gate them. Obvious-feeling facts are where conflation errors (similar names, dates, versions) hide.
- **Quotes**: a quotation must match the source's wording. Wording taken from a secondary article and attributed to the primary source fails the gate.
