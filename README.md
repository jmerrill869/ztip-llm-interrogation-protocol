# James Merrill's Zero-Trust Interrogation Protocol (ZTIP)

**A method for checking AI answers before you rely on them.**

Author: James Merrill · Version 1.2.1 · December 2026

Version 1.2.1 is the current release: the v1.2 protocol and manuscript, unchanged, plus the first pilot test results.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25026656.svg)](https://doi.org/10.5281/zenodo.25026656) [![Hugging Face Space](https://img.shields.io/badge/%F0%9F%A4%97%20Live%20demo-Hugging%20Face-yellow)](https://huggingface.co/spaces/Jmerrill86/ZTIP)

**Live demo:** try James Merrill's Zero-Trust Interrogation Protocol (ZTIP) in your browser at [huggingface.co/spaces/Jmerrill86/ZTIP](https://huggingface.co/spaces/Jmerrill86/ZTIP) (bring your own Anthropic API key).

📄 **[Read the manuscript, v1.2 (PDF)](ZTIP_Research_Manuscript_v1.2.pdf)**

**What's new in v1.2:** each interrogation technique is now tied to published, non-coercive doctrine and research (U.S. Army FM 2-22.3, the High-Value Detainee Interrogation Group, Strategic Use of Evidence, the Scharff technique and the PEACE model). Evidence is graded on FM 2-22.3's source reliability (A–F) and information credibility (1–6) scales; the model sees evidence only after it commits to an answer; an agreement test checks whether it accepts planted false claims; and a sixth stage, Evaluate, logs whether sealed answers held up. The paper was run through James Merrill's Zero-Trust Interrogation Protocol (ZTIP) v1.2 before release; see the [review record](reviews/ZTIP_v1.2_Self_Review_Record.md). [Version 1.1](ZTIP_Research_Manuscript_v1.1.pdf) and [version 1.0](ZTIP_Research_Manuscript_v1.0.pdf) are kept for reference.

---

## What it is

Generative AI produces answers that sound authoritative whether or not they are true. James Merrill's Zero-Trust Interrogation Protocol (ZTIP) is a human-accountable review protocol that treats every material claim in an AI output as unverified until it is traced to a real source that actually supports it.

It combines two disciplines:
- **Zero-trust security:** never trust, always verify.
- **HUMINT interrogation:** test a source's statements with control questions, repetition, and challenge before relying on them.

## The six stages

![James Merrill's Zero-Trust Interrogation Protocol (ZTIP) six-stage workflow](ztip_workflow.png)

1. **Scope Check (Reframe Loop):** confirm the prompt has measurable criteria; reframe it if not.
2. **Break Down & Interrogate:** isolate every material claim and question the model on each, showing it evidence only after it commits to an answer.
3. **Source Gate:** pass/fail. The source must exist *and* directly support the claim.
4. **Grade the Evidence:** rate each source A–F and each claim 1–6 (FM 2-22.3, Appendix B); document conflicting sources as ranges.
5. **Confidence & Sealing:** strip failed claims, rate confidence, and sign off on an auditable sealed response.
6. **Evaluate:** log whether the sealed answer held up, to calibrate grades and source ratings over time.

## The four operating modes

STANDARD is the default.

- **STANDARD:** sealed response plus the full review record
- **SILENT:** sealed response only; the record goes to a review log
- **HARD_GATE:** withholds the answer if confidence is low or the key claims are stripped, and lists what a human must check
- **OFF:** normal answer, no protocol

## Use James Merrill's Zero-Trust Interrogation Protocol (ZTIP)

James Merrill's Zero-Trust Interrogation Protocol (ZTIP) is a review method you can apply by hand to any AI output, or run inside Claude with the plugin.

| Resource | Formats |
|---|---|
| **Review Worksheet:** one per AI output; walks through all six stages | [Markdown](templates/ZTIP_Review_Worksheet.md) · [Word](templates/ZTIP_Review_Worksheet.docx) |
| **Interrogation Prompt Kit:** ready-to-paste prompts for each stage | [Markdown](prompts/ZTIP_Interrogation_Prompt_Kit.md) · [Word](prompts/ZTIP_Interrogation_Prompt_Kit.docx) |
| **Claude Plugin:** runs all six stages inside Claude and returns a sealed response with a review record | [ztip.plugin](plugin/ztip.plugin) · [How to install and use](plugin/README.md) |

**Quick start:** open the worksheet → run the Stage 1 and Stage 2 prompts against your AI answer → check each claim's source yourself (Stage 3) → code each claim A–F / 1–6, strip, and seal → log the outcome later (Stage 6).

## Status

James Merrill's Zero-Trust Interrogation Protocol (ZTIP) is an emerging methodology. It has not yet been validated at enterprise scale. Section 6 of the manuscript sets out the evaluation plan.

**Pilot test (December 2026):** a blind A/B pilot of James Merrill's Zero-Trust Interrogation Protocol (ZTIP) v1.0 against plain Claude (37 unique questions, 54 answers per arm across three runs) found 1 false claim under James Merrill's Zero-Trust Interrogation Protocol (ZTIP) against 10 without it. On the hard question set, James Merrill's Zero-Trust Interrogation Protocol (ZTIP) made 0 false claims against 2.9 per 10 answers for plain Claude without web search. Read the [pilot results](evaluation/pilot-2026-12/RESULTS.md); the test scripts, questions and graded raw files are in the same folder.

**First live demo run (December 12, 2026):** the [Hugging Face Space](https://huggingface.co/spaces/Jmerrill86/ZTIP) answered a SAM registration question with 0 false claims retained. It stripped one true claim because it had only seen search snippets, so the Space now reads every source page before a claim can pass. See the [demo run write-up](evaluation/demo-runs/2026-12-12-sam-registration.md).

## How to cite

Merrill, J. (2026). *James Merrill's Zero-Trust Interrogation Protocol (ZTIP) — A method for checking AI answers before you rely on them* (Version 1.2.1) [Preprint]. Zenodo. https://doi.org/10.5281/zenodo.25098149

To cite all versions, use the concept DOI [10.5281/zenodo.25026656](https://doi.org/10.5281/zenodo.25026656), which always points to the latest version.

## License

Manuscript and figures © 2026 James Merrill, licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). You may share and adapt this work with attribution.
