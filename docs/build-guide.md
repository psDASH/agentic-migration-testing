# BUILD GUIDE — how to stand these up

## Step 0 — Approvals and rails (before any code)
Confirm the approved LLM endpoint in the approved environment (Azure OpenAI / Bedrock / vendor enterprise API with zero-data-retention terms — whatever approved service stack approves). Turn on full prompt/response logging to a controlled store: that log is your audit trail and your model risk governance evidence. Register the use case with model risk using the one-pager framing: *retrieval-grounded extraction and generation, human-ratified, no autonomous decisions, Tier 1–2 data only.* Agree the human gates (who ratifies rules, who confirms triage) by name.

## Step 1 — Corpus and retrieval (week 1)
Collect Tier-1 artifacts into a versioned document store (even SharePoint + a manifest CSV works to start: source_id, name, type, version, owner, date). Convert to text (parameter exports → CSV/flat text; PDFs → extracted text with page anchors). Assign stable `source_id`s — evidence links depend on them. For large corpora add retrieval (a vector index) later; for the pilot, deliberate batching by domain beats RAG — you control exactly what the model saw, which makes evidence checking trivial.

## Step 2 — Schemas and stores (week 1–2)
Define the JSON schemas above in a schema registry (even a `/schemas` folder in git). Stand up the catalog store — a simple relational model is enough: `rules`, `evidence`, `questions`, `features`, `checks`, `diffs`, `triage`, linked by ids. This database IS the traceability matrix; the dashboard is just a view on it.

## Step 3 — Orchestration (week 2)
Start with the simplest thing that works: a Python pipeline (plain scripts or LangGraph/PydanticAI if the team prefers) that does: batch → call Agent 1 → validate JSON (schema + Agent 7) → load to store → merge/dedupe pass → Agent 2 → export backlog. Deterministic code between agents; LLM calls only where judgment is needed. Version every prompt in git; stamp prompt version + model version on every stored output (auditors will ask).

## Step 4 — Prove Agent 1 + 2 on one product family (weeks 2–4)
Pick one deposits product family. Build a small **golden set** first: 30–50 rules hand-mined by an SME from the same artifacts. Run Agent 1; score precision (are emitted rules real?) and recall (what did it miss?) against the golden set; tune batching and prompt until precision on HIGH-confidence rules is where SMEs trust it (target: >90% of HIGH-confidence rules ratified unchanged). Run Agent 2; have a real SME answer one backlog export end-to-end — the workflow friction you find here is the thing to fix before scaling.

## Step 5 — Wire Test Designer into AUTOMATELY (weeks 4–6)
Extract the step catalog from the existing AUTOMATELY suite (a script that lists all step-definition phrases). Feed it into Agent 3. Generated features go in via PR — human review is the ratification. Dry-run parse in CI (Gherkin lint + undefined-step detection). Hand `new_steps[]` to Devin with template 1. Success measure: first agent-designed scenario executing green in AUTOMATELY against a lower environment.

## Step 6 — Recon suite (weeks 5–8, needs the mapping spec)
Run Agent 4 on the mapping spec. Data engineer reviews the generated checks (this review is faster than writing them — that's the pitch metric). Devin builds the runner (template 3). Execute on the first available mock-conversion extract; results feed Agent 5 triage; humans confirm classifications in defect tooling. Capture "defects found per mock conversion vs. manual baseline" from day one — it's a committed pilot KPI.

## Step 7 — Ranker + dashboards (weeks 7–10)
Agent 6 consumes the store plus Tier-3 aggregates. Publish two views: the traceability matrix (rule → evidence → SME sign-off → features → last run result) and the risk/coverage view. These two screens are what you demo to leadership and, eventually, to auditors.

## Step 8 — Hardening for waves
Add: automatic re-mining when an artifact version changes (diff old vs. new rules); regression pack tagging per wave; the approved-delta register as a first-class store feeding Agent 5; prompt-injection screening on ingested documents; periodic re-validation sampling (Agent 7 on N% of everything, every wave) so quality doesn't silently drift.

## Practical settings and habits
Temperature 0–0.2 everywhere; JSON/structured-output mode on. Keep batches comfortably inside context — quality collapses quietly when you stuff the window. Log token counts and cost per artifact per agent (leadership will ask; the number is small and makes the case). Never let two agents "agree" silently — every hop through the pipeline is either deterministic code or lands in a human-visible store. And keep one file — this one — as the canonical prompt registry: date every change, note why, and re-run the golden set after any prompt edit.

---
*Personal working record — prompts are templates; replace placeholders and re-validate against the golden set after any modification.*