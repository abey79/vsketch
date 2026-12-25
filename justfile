# install a complete dev environment
install:
  uv sync --all-groups

# update the lockfile
update-deps:
  uv lock --upgrade

# format the code
format:
    uv run ruff check --fix --output-format=full vsketch vsketch_cli examples tests
    uv run ruff format vsketch vsketch_cli examples tests

# check the formatting and run static analysis
lint:
    uv run ruff check --output-format=full vsketch vsketch_cli examples tests
    uv run ruff format --check vsketch vsketch_cli examples tests
    uv run mypy

# run all tests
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

# clean the documentations build file
docs-clean:
  rm -rf docs/_build docs/api docs/autoapi
