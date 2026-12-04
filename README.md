# Agentic Migration Testing Prompt Library

A neutral, reusable prompt library and implementation guide for AI-assisted migration testing.

The materials define a human-approved workflow for extracting requirements, identifying gaps, generating test designs, reconciling migrated data, triaging mismatches, ranking coverage risk, and validating agent output.

## Repository layout

- `prompts/` — each reusable prompt is stored independently.
- `docs/build-guide.md` — the staged implementation guide.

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

## Usage

1. Read `prompts/00-global-guardrails.md` and prepend it to each agent system prompt.
2. Select the prompt matching the workflow stage.
3. Fill only the `{{PLACEHOLDER}}` values using approved project inputs.
4. Validate the returned JSON against the project schema before storing or forwarding it.
5. Preserve prompt versions and reviewer decisions in the project audit trail.

## Ownership

Maintained by Prem Sagar Dash (`psDASH`).
