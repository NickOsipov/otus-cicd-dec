test:
	pytest --cov=src tests

linters:
	isort --profile black src tests
	black src tests
	ruff check src tests

security:
	bandit -r src

pre-commit:
	pre-commit run --all-files
