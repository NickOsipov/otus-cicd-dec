export PYTHONPATH=.

test:
	uv run pytest --cov=src tests

linters:
	uv run isort --profile black src tests
	uv run black src tests
	uv run ruff check src tests

security:
	uv run bandit -r src

pre-commit:
	uv run pre-commit run --all-files
