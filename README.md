# PyLSL Learning Repository

Python + Flask + SQLite + Docker scaffolding for scientific learning workflows.

## Core Features
- Scientific project layout with data, notebooks, experiments, and reports.
- Static checks: ruff, black, mypy, bandit.
- Test pipeline with pytest and coverage.
- CD pipeline for Docker image publishing to GHCR.

## Tech Stack
- Language: Python 3.11+
- Framework: Flask
- Database: SQLite
- Deployment: Docker

## Quick Start
1. Initialize conda dev environment.
2. Copy env file.
3. Run app.

```bash
bash scripts/setup.sh
conda activate pylsl-learning
cp .env.example .env
python -m src.pylsl_learning.main
```

## Quality Gates
```bash
make check
```

## Project Layout
See docs in docs/architecture/overview.md.

## Troubleshooting
- Linux pylsl shared library access issue: docs/troubleshooting/pylsl_linux_library_access.md
