# factory-smoke

A toy Python repo for smoke-testing the factory skill.

- Python 3.12, no dependencies beyond pytest and pytest-cov.
- Tests: `python -m pytest -q`.
- Lint: `python -m ruff check .`.
- Verify: prove changes with the `verify` skill in `.agents/skills/verify/SKILL.md`. The factory gate runs `.factory/checks.sh`.
