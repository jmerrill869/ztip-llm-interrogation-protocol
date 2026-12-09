# ZTIP: Zero-Trust Interrogation Protocol

**An AI assurance framework for accurate, defensible, and auditable AI decision support.**

Author: James Merrill · Version 1.0 · December 2026

📄 **[Read the manuscript (PDF)](ZTIP_Research_Manuscript_v1.0.pdf)**

---

## What it is

Generative AI produces answers that sound authoritative whether or not they are true. ZTIP is a human-accountable review protocol that treats every material claim in an AI output as unverified until it is traced to a real source that actually supports it.

It combines two disciplines:
- **Zero-trust security:** never trust, always verify.
- **HUMINT interrogation:** test a source's statements with control questions, repetition, and challenge before relying on them.

## The five stages

![ZTIP five-stage workflow](ztip_workflow.png)

1. **Scope Check (Reframe Loop):** confirm the prompt has measurable criteria; reframe it if not.
2. **Claim Decomposition & Interrogation:** isolate every material claim and cross-examine the model on each.
3. **Source Gate:** pass/fail. The source must exist *and* directly support the claim.
4. **Evidence Grading:** grade surviving claims; document conflicting sources as ranges.
5. **Confidence & Sealing:** strip failed claims, rate confidence, and sign off on an auditable sealed response.

## Use ZTIP

ZTIP is a review method you can apply by hand to any AI output, or run inside Claude with the plugin.

| Resource | Formats |
|---|---|
| **Review Worksheet:** one per AI output; walks through all five stages | [Markdown](templates/ZTIP_Review_Worksheet.md) · [Word](templates/ZTIP_Review_Worksheet.docx) |
| **Interrogation Prompt Kit:** ready-to-paste prompts for each stage | [Markdown](prompts/ZTIP_Interrogation_Prompt_Kit.md) · [Word](prompts/ZTIP_Interrogation_Prompt_Kit.docx) |
| **Claude Plugin:** runs all five stages inside Claude and returns a sealed response with a review record | [ztip.plugin](plugin/ztip.plugin) · [How to install and use](plugin/README.md) |

**Quick start:** open the worksheet → run the Stage 1 and Stage 2 prompts against your AI answer → check each claim's source yourself (Stage 3) → grade, strip, and seal.

## Status

ZTIP is an emerging methodology. It has not yet been validated at enterprise scale; the manuscript lays out a research roadmap for pilots, inter-reviewer consistency studies, and confidence calibration.

## How to cite

Merrill, J. (2026). *ZTIP: Zero-Trust Interrogation Protocol — An AI assurance framework for accurate, defensible, and auditable AI decision support* (Version 1.0). GitHub. https://github.com/jmerrill869/ztip-llm-interrogation-protocol

## License

Manuscript and figures © 2026 James Merrill, licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). You may share and adapt this work with attribution.
