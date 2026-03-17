#!/usr/bin/env bash
set -e
ruff check .
black --check .
mypy src
bandit -q -r src
