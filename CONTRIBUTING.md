# Contributing

## How can you help?

Here is what you can do to help the project:

* Use *vsketch* and let people know about it.
* Give any type of feedback (what works well, missing features, possible API improvement, bugs, etc.) by opening an [issue](https://github.com/abey79/vsketch/issues) or contacting the author.
* Contribute to the improvement of the [documentation](https://vsketch.readthedocs.io/en/latest/).
* Contribute code via [pull requests](https://github.com/abey79/vsketch/pulls).

In case of doubt, let's get the discussion started on the [DrawingBots Discord server](https://discordapp.com/invite/XHP3dBg).


## Development environment

*vsketch* uses [Poetry](https://python-poetry.org) for packaging and dependency management (see its [installation instructions](https://python-poetry.org/docs/#installation)). Common development tasks are available as [just](https://just.systems) recipes, which must be installed as well.

You can then download *vsketch*, prepare a virtual environment and install all dependencies with a few commands:

```bash
git clone https://github.com/abey79/vsketch
cd vsketch
just install
```

You can execute *vsketch* (which is installed in the project's virtual environment managed by Poetry) with the `poetry run` command:

```bash
poetry run vsk run examples/quick_draw
```

Alternatively, you can activate the virtual environment and then directly use *vsketch*:

```bash
eval $(poetry env activate)
vsk run examples/quick_draw
```

Run `just --list` to see all the available recipes. The commands below work whether or not the virtual environment is activated.


## Running the tests

You can run the tests with the following command:

```bash
poetry run just test
```

Some tests are slow and skipped by default. Use this command to include them, as the CI does:

```bash
poetry run just test --runslow
```


## Formatting and linting

You can format the code (black and isort) and run the linters (black, isort, and mypy) with the following commands:

```bash
poetry run just format
poetry run just lint
```


## Building the documentation

You can build the documentation, or run a live server that rebuilds it on changes, with the following commands:

```bash
poetry run just docs-build
poetry run just docs-live
```


## Donations

You can help the project by making a [Ko-Fi donation](https://ko-fi.com/abey79) or [sponsoring me](https://github.com/sponsors/abey79) on GitHub. The funds will be used to cover my development costs.
