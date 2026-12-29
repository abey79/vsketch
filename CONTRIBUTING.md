# Contributing

## How can you help?

Here is what you can do to help the project:

* Use *vsketch* and let people know about it.
* Give any type of feedback (what works well, missing features, possible API improvement, bugs, etc.) by opening an [issue](https://github.com/abey79/vsketch/issues) or contacting the author.
* Contribute to the improvement of the [documentation](https://vsketch.readthedocs.io/en/latest/).
* Contribute code via [pull requests](https://github.com/abey79/vsketch/pulls).

In case of doubt, let's get the discussion started on the [DrawingBots Discord server](https://discordapp.com/invite/XHP3dBg).


## Development environment

*vsketch* uses [uv](https://docs.astral.sh/uv/) for packaging and dependency management. See its [installation instructions](https://docs.astral.sh/uv/getting-started/installation/). uv also downloads a suitable version of Python if needed.

You can then download *vsketch*, prepare a virtual environment and install all dependencies with a few commands:

```bash
git clone https://github.com/abey79/vsketch
cd vsketch
uv sync --all-groups
```

You can execute *vsketch* (which is installed in the project's virtual environment managed by uv) with the `uv run` command:

```bash
uv run vsk run examples/quick_draw
```

Alternatively, you can activate the virtual environment and then directly use *vsketch*:

```bash
source .venv/bin/activate  # on Windows: .venv\Scripts\activate
vsk run examples/quick_draw
```

Common development tasks are available as [just](https://just.systems) recipes (run `uv run just --list` to see them all).


## Running the tests

You can run the tests with the following command:

```bash
uv run just test
```

Some tests compare the geometry of sketches to the SVG files in `tests/snapshots`. When one of them fails, the actual output is saved in `test_report_snapshots` (CI uploads it as an artifact). If the change is intended, or after adding such a test, update the snapshots and review them before committing:

```bash
uv run just test --store-snapshots
```

Tests whose snapshot was just stored are reported as skipped: run them again to check that they pass. When renaming or removing such a test, delete its old snapshot.


## Formatting and linting

You can format the code and run the linters (ruff and mypy) with the following commands:

```bash
uv run just format
uv run just lint
```


## Changelog

Do not edit `CHANGELOG.md` directly. Instead, describe your change in a new file in the `changelog.d` directory, for example `changelog.d/vsk-duplicate-command.md`:

```markdown
---
type: feature
---

Added a `vsk duplicate` command to create a sketch from an existing one
```

The type is one of `feature`, `bugfix`, `api`, or `misc`. The PR number and contributor acknowledgement are added automatically at release time. See [`changelog.d/README.md`](https://github.com/abey79/vsketch/blob/master/changelog.d/README.md) for details, including the labels that maintainers can set when no fragment is needed, and how to change an entry during the release candidate phase.

Maintainers assemble the fragments into `CHANGELOG.md` when making a release (see [`RELEASE.md`](https://github.com/abey79/vsketch/blob/master/RELEASE.md)).


## Building the documentation

You can build the documentation, or run a live server that rebuilds it on changes, with the following commands:

```bash
uv run just docs-build
uv run just docs-live
```


## Donations

You can help the project by making a [Ko-Fi donation](https://ko-fi.com/abey79) or [sponsoring me](https://github.com/sponsors/abey79) on GitHub. The funds will be used to cover my development costs.
