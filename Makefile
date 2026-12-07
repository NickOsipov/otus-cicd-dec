test:
	pytest --cov=src tests

linters:
	ruff check src tests
	black src tests
	isort --profile black src tests

security:
	bandit -r src