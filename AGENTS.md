# Agent guidelines

*vsketch* is a Python generative art toolkit for pen plotters, built on [*vpype*](https://github.com/abey79/vpype). See `CONTRIBUTING.md` for the development setup, `RELEASE.md` for the release process, and `.github/pull_request_template.md` for what a PR must cover.

## Layout

- `vsketch/`: the public API used to write sketches (`Vsketch`, `Shape`, `SketchClass`, `Param`).
- `vsketch_cli/`: the `vsk` command-line tool, including the interactive viewer (PySide6), which extends the one from *vpype*.
- `examples/`: example sketches, run by the test suite (`tests/test_examples.py`).
- `tests/`: pytest suite. The viewer is not covered. Tests using the `assert_snapshot` fixture compare geometry to `tests/snapshots/`: only update a snapshot if its change is intended.
- `docs/`: Sphinx documentation, built with warnings treated as errors on Read the Docs. The API reference is generated from the docstrings in `vsketch/`.

## Commands

Development tasks are `just` recipes. Run `uv run just --list` to see them, and read the `justfile` for details. When adding or changing a recipe, keep the comment above it accurate: it is the documentation shown by `--list`.

To run the working tree, use `uv run vsk ...`. A bare `vsk` may be a separate, globally installed version.

## Rules

- **Never edit `CHANGELOG.md` for a change.** Add a fragment to `changelog.d/`, or edit the existing one if the change builds on unreleased work. Read `changelog.d/README.md` first.
- Command docstrings are the user-facing help. Docstrings in `vsketch/` are the user-facing API reference.
- After changing dependencies or `requires-python` in `pyproject.toml`, run `uv lock` and commit `uv.lock`.

## Python versions

`requires-python` has a lower bound only. Do not add an upper bound: uv ignores it when installing *vsketch* as a package, and it makes pip silently fall back to an older release if one allows the user's Python version. In the repository, `.python-version` makes uv use the recommended version for development.

CI tests only the oldest supported version and the recommended one. Versions in between are supported but not tested.

### Recommended version

This is the latest version that *vsketch* and all its dependencies are tested with. When updating dependencies or preparing a release, check whether a newer stable Python version can be recommended:

1. Check that the locked *vpype* release officially supports that version (see its classifiers on [PyPI](https://pypi.org/project/vpype/)). The next step does not detect this, as uv ignores the upper bound that older *vpype* releases have.
2. Run `uv run just check-python 3.X`. It fails if a locked runtime dependency has no wheel for that version. It only covers the current platform: CI has the final say.
3. If either check fails, keep the current version and mention which dependency is blocking. Do not work around it by pinning an older dependency.
4. If both pass, propose the bump as a separate PR. Update:
   - `.github/workflows/`: `PRIMARY_PYTHON` and the matrix in `python-lint-tests.yml`, and the version in `release.yml`
   - `.python-version` and `.readthedocs.yml`
   - the classifiers in `pyproject.toml`
   - `README.md` and `docs/install.rst`
   - the changelog fragment

### Oldest supported version

Keep it until it gets in the way. Raise it only if **both** conditions are met:

1. It helps the project: for example, a dependency update we want requires it, a newer language feature would clearly simplify the code, or the old version is end-of-life and causes maintenance work. Age alone is not a reason.
2. The three latest stable Python versions remain allowed by `requires-python`. For example, while 3.15 is the latest, 3.12 may be dropped, but 3.13 may not.

"Latest" means the latest stable Python release, not the version *vsketch* recommends.

When raising it, update `requires-python`, the classifiers, and ruff's `target-version` in `pyproject.toml`, the CI matrix, `docs/install.rst`, and the changelog fragment, then run `uv lock`, `uv run just format`, and `uv run just lint`.
