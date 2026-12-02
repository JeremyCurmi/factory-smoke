#!/usr/bin/env bash
# The factory gate's checks: the same steps as CI's required `test` job.
# Installs into a throwaway venv, so the checkout stays clean.
set -euo pipefail

venv="$(mktemp -d)/venv"
trap 'rm -rf "$(dirname "$venv")"' EXIT
python3 -m venv "$venv"
"$venv/bin/pip" install -q pytest pytest-cov ruff

export PYTHONDONTWRITEBYTECODE=1
"$venv/bin/ruff" check --no-cache .
"$venv/bin/python" -m pytest -q -p no:cacheprovider
