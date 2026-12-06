# Python implementation

This folder contains a small, dependency-free demonstration harness. It uses a
deterministic mock provider so reviewers can run it without credentials, then
inspect the same stages that an external model integration would use:

1. redact common PII-like values;
2. extract structured requirements;
3. build validation checks;
4. reconcile source and target records; and
5. report simple evaluation metrics.

Run from the repository root:

```bash
python -m scripts.demo
python -m unittest discover -s tests -v
```

The mock mode is intentionally the default. A provider adapter can be added
later without putting credentials in fixtures, prompts, or source code.
