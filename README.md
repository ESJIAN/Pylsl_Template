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
1. Create virtual environment.
2. Install dependencies.
3. Copy env file.
4. Run app.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt -r requirements-dev.txt
cp .env.example .env
python -m src.pylsl_learning.main
```

## Quality Gates
```bash
make check
```

## Project Layout
See docs in docs/architecture/overview.md.
