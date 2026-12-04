## Executor task prompts (implementation, not design)

The implementation team works from tickets, not system prompts. Reusable task templates:

```
1) IMPLEMENT STEPS: "In repo {{AUTOMATELY_REPO}}, implement Python step
definitions for the following new Gherkin step phrases: {{new_steps[]}}.
Follow the existing step-definition conventions in {{PATH}} (fixtures,
page objects/API clients, assertion helpers). Add unit tests. Do not
modify existing steps. Open a PR titled 'steps: {{rule_id batch}}'."

2) SELF-HEAL: "The following AUTOMATELY scenarios fail after target release
{{RELEASE}}: {{failure list + logs}}. Determine for each whether the
failure is (a) an application defect or (b) a broken locator/contract in
test code. Fix ONLY category (b). For category (a), write a defect summary
with evidence instead. PR + summary table."

3) HARNESS BUILD: "Create a runner that executes the reconciliation check
catalog {{checks.json}} against connections {{SRC}}/{{TGT}} defined in
config (no hardcoded credentials), writes per-check results to
{{RESULTS_TABLE}} with run_id/wave_id, and emits a summary markdown.
Include retry/timeout handling and unit tests with mocked connections."
```
