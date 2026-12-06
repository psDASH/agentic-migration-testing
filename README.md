# Agentic Migration Testing Prompt Library

A neutral, reusable prompt library and implementation guide for AI-assisted migration testing.

The materials define a human-approved workflow for extracting requirements, identifying gaps, generating test designs, reconciling migrated data, triaging mismatches, ranking coverage risk, and validating agent output.

## What is included

This is now a runnable Python demonstration, not only a prompt collection. The
default mock-provider path is deterministic and needs no API key. It redacts
common PII-like values, extracts structured requirements, creates checks,
reconciles source and target records, and reports basic evaluation metrics.

## Repository layout

- `prompts/` — each reusable prompt is stored independently.
- `docs/build-guide.md` — the staged implementation guide.
- `scripts/` — dependency-free Python harness and command-line demo.
- `schemas/` — JSON Schema for structured agent output.
- `fixtures/` — sanitized example migration input.
- `tests/` — automated tests for redaction and reconciliation behavior.

## Prompt set

1. Requirements Miner
2. Gap Interrogator
3. Test Designer
4. Reconciliation Engineer
5. Mismatch Triage
6. Coverage & Risk Ranker
7. Critic / Validator
8. Executor task templates

## Neutrality and safety

The content is intentionally industry-neutral and platform-neutral. Set `{{SECTOR}}` to the applicable industry or operating domain. Replace other placeholders only with approved project-specific values. Do not include credentials, unmasked personal data, production identifiers, or confidential source artifacts in prompts or examples.

All generated outputs are recommendations for named human reviewers. The prompts require evidence references, structured output, explicit uncertainty, and human approval gates.

## Quick start

From the repository root:

```bash
python -m scripts.demo
python -m unittest discover -s tests -v
```

The demo prints structured requirements, generated checks, a detected mismatch,
and evaluation metrics. It is intentionally safe to run without credentials.

## Prompt usage

1. Read `prompts/00-global-guardrails.md` and prepend it to each agent system prompt.
2. Select the prompt matching the workflow stage.
3. Fill only the `{{PLACEHOLDER}}` values using approved project inputs.
4. Validate the returned JSON against the project schema before storing or forwarding it.
5. Preserve prompt versions and reviewer decisions in the project audit trail.

## Extension path

The deterministic harness is the baseline for local evaluation. A provider
adapter can be added behind the same stages for a selected OpenAI-compatible
endpoint, while keeping redaction, schema validation, evidence references, and
human review in the application layer. Credentials should remain in local
environment variables and never in fixtures, prompts, source code, or commits.

## Ownership

Maintained by DASH (`psDASH`).
