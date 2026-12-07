test:
	PYTHONPATH=. uv run pytest --cov=src tests

linters:
	PYTHONPATH=. uv run isort --profile black src tests
	PYTHONPATH=. uv run black src tests
	PYTHONPATH=. uv run ruff check src tests

security:
	PYTHONPATH=. uv run bandit -r src

pre-commit:
	PYTHONPATH=. uv run pre-commit run --all-files
