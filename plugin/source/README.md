# ZTIP Claude Plugin

Runs the ZTIP (Zero-Trust Interrogation Protocol) v1.0 inside Claude. Every material claim in an answer stays unverified until it is traced to a real source that directly supports it.

Created by James Merrill · CC BY 4.0 · https://github.com/jmerrill869/ztip-llm-interrogation-protocol

## Install

Download `ztip.plugin` and add it to Claude (open the file in the Claude app and accept the plugin).

## Use

Ask a question and say "run ZTIP", or type `/ztip` and your question. You can also paste an answer from another AI and ask Claude to ZTIP it.

Modes (STANDARD is the default):

- **STANDARD:** sealed response plus the full review record
- **SILENT:** sealed response only; the record goes to `ztip-review-log.md`
- **HARD_GATE:** withholds the answer if confidence is low or the key claims are stripped, and lists what a human must check
- **OFF:** normal answer, no protocol

## The five stages

1. **Scope Check (Reframe Loop):** turn the prompt into a measurable, bounded question.
2. **Claim Decomposition & Interrogation:** list every material claim and test it with provenance, repetition, control, challenge and independent-corroboration techniques.
3. **Source Gate:** pass/fail. The source must exist and directly support the claim.
4. **Evidence Grading:** grade surviving claims; record conflicting sources as ranges.
5. **Confidence & Sealing:** strip failed claims, rate confidence, and produce a sealed response with a review record.

ZTIP is human-accountable: the plugin does the review work, but a named reviewer still confirms the sources before an answer is used for a decision.

Works best with web search turned on, so sources are checked live.
