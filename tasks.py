from invoke import task

@task
def linters(c):
    c.run("isort --profile black src tests", pty=True)
    c.run("black src tests", pty=True)
    c.run("ruff check src tests", pty=True)

@task
def test(c):
    c.run("PYTHONPATH=. pytest --cov=src tests", pty=True)

@task
def security(c):
    c.run("bandit -r src", pty=True)

@task
def pre_commit(c):
    c.run("pre-commit run --all-files", pty=True)

@task
def deploy(c):
    c.run("git pull origin main", pty=True)
    c.run("uv sync", pty=True)
    c.run("bash scripts/entrypoint.sh", pty=True)

