# install a complete dev environment
install:
  uv sync --all-groups

# update the lockfile
update-deps:
  uv lock --upgrade

# fix lint errors where possible and format the code (ruff)
format:
    uv run ruff check --fix --output-format=full vsketch vsketch_cli examples tests
    uv run ruff format vsketch vsketch_cli examples tests

# check linting, formatting, and types without changing files (ruff, mypy)
lint:
    uv run ruff check --output-format=full vsketch vsketch_cli examples tests
    uv run ruff format --check vsketch vsketch_cli examples tests
    uv run mypy

# run the tests, all by default (accepts pytest arguments, e.g. tests/test_param.py)
test *args='':
  uv run pytest {{args}}

# run previously failed tests
test-failed:
  uv run pytest --last-failed

# build the documentation
docs-build:
  uv run --group docs sphinx-build -b html docs docs/_build

# run a live server for the documentation
docs-live:
  uv run --group docs sphinx-autobuild --watch CONTRIBUTING.md docs docs/_build/html/

# assemble the changelog fragments into CHANGELOG.md (use --dry-run to preview)
changelog version *args='':
  uv run python scripts/changelog.py build {{version}} {{args}}

# delete the documentation build files
docs-clean:
  rm -rf docs/_build docs/api docs/autoapi

# check that all locked runtime dependencies have a wheel for a Python version (e.g. 3.14), on this platform
check-python version:
  UV_PROJECT_ENVIRONMENT=.venv-check-python uv sync --locked --no-default-groups --no-install-project --no-build --dry-run --python {{version}}
