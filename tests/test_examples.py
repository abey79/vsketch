import pathlib

import pytest
from click.testing import CliRunner

from vsketch_cli.cli import _find_sketch_script, cli
from vsketch_cli.utils import load_sketch_class

EXAMPLES = pathlib.Path(__file__).parent.parent.absolute() / "examples"
EXAMPLE_PATHS = sorted(
    path
    for path in EXAMPLES.iterdir()
    if path.is_dir() and not path.name.startswith((".", "_"))
)

# Examples whose geometry is not compared to a snapshot.
NO_SNAPSHOT = {
    "quick_draw",  # depends on downloaded data
    "hidden_line_removal",  # depends on whether the occult plug-in is installed
    "shape_pixel",  # its number of points depends on rounding errors
    # the snapshot would be larger than 300 kB
    "bezier_bugs",
    "noise_bezier",
    "prime_circles",
    "random_flower",
    "random_lines",
    "shape_basic",
    "shape_playground",
    "shapely",
}

runner = CliRunner()


@pytest.mark.parametrize("path", EXAMPLE_PATHS)
def test_examples(tmp_path, path):
    # Note: split is needed to avoid `invoke`'s preprocessor to eat Windows' path backslashes
    res = runner.invoke(
        cli, f"save --name test_output --destination {tmp_path} {str(path)}".split()
    )
    assert res.exit_code == 0
    assert (pathlib.Path(tmp_path) / "test_output.svg").exists()


@pytest.mark.parametrize(
    "path",
    [path for path in EXAMPLE_PATHS if path.name not in NO_SNAPSHOT],
    ids=lambda path: path.name,
)
def test_example_snapshots(path, assert_snapshot):
    sketch_class = load_sketch_class(_find_sketch_script(path))
    assert sketch_class is not None

    # The vpype commands usually run by `finalize()`, such as linesimplify and linesort, give
    # slightly different results across platforms.
    sketch = sketch_class.execute(seed=1, finalize=False)
    assert sketch is not None
    assert_snapshot(sketch.vsk)
