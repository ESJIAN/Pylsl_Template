.PHONY: install lint format typecheck security test check run

install:
pip install -r requirements.txt -r requirements-dev.txt

lint:
ruff check .
black --check .

format:
black .
ruff check . --fix

typecheck:
mypy src

security:
bandit -q -r src

test:
pytest

check: lint typecheck security test

run:
python -m src.pylsl_learning.main
