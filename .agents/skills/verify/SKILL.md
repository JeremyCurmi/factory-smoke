---
name: verify
description: How to prove a change to factory-smoke works. Use before proving any Done when line in this repo.
---

# Verify factory-smoke

factory-smoke is one Python module, `calc.py`, with no services, no database and no UI.

## Testing types

| Type | Supported | How |
|---|---|---|
| Unit | yes | `python -m pytest -q` from the repo root (pytest and pytest-cov, Python 3.10+). Tests live in `tests/test_<module>.py`. |
| Local stack | yes, as a CLI call | The "stack" is the module itself at the head: `python -c 'import calc; print(calc.<fn>(...))'` from the repo root. No services boot. |
| Integration, Browser UI, Mobile UI, e2e, Eval | no | Nothing here to run them against. |

The gate's checks are `.factory/checks.sh`: ruff, then pytest, the same as CI's required `test` job.

## Evidence

One bundle per Done when line, `evidence/<AC>-<sha7>-api-after/`, with:

- `command.txt`: the exact command run.
- `output.txt`: its stdout and exit code.
- `manifest.json`: `ac`, `kind` (`unit` or `cli`), `platform: api`, `label`, `commit` (full SHA of a clean head), `dirty: false`, `verdict`, `files`, `env: local`, and `services: [{"repo": "JeremyCurmi/factory-smoke", "ref": "<branch>", "sha": "<head>", "via": "src"}]`.

Validate with the factory's `evidence.py check <bundles> --commit <head> --repos JeremyCurmi/factory-smoke`. Push bundles to the branch `factory-evidence/<branch>` and link their GitHub URLs from the PR's proof table.
