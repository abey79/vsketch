# install a complete dev environment
install:
  poetry install --with docs,dev

# update Poetry's lockfile
update-deps:
  poetry update

# format the code
format:
    ruff format vsketch vsketch_cli examples tests
    ruff check --fix --output-format=full vsketch vsketch_cli examples tests

# check the formatting and run static analysis
lint:
    ruff check --output-format=full vsketch vsketch_cli examples tests
    ruff format --check vsketch vsketch_cli examples tests
    mypy

# run all tests
test *args='':
  pytest {{args}}

# run previously failed tests
test-failed:
  pytest --last-failed

# build the documentation
docs-build:
  sphinx-build -b html docs docs/_build

# run a live server for the documentation
docs-live:
  sphinx-autobuild --watch CONTRIBUTING.md docs docs/_build/html/

# clean the documentations build file
docs-clean:
  rm -rf docs/_build docs/api docs/autoapi
