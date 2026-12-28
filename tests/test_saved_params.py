import json
import xml.etree.ElementTree as ET

import numpy as np
from click.testing import CliRunner

from vsketch_cli.cli import cli
from vsketch_cli.utils import params_to_json

SKETCH = """
import vsketch

class MySketch(vsketch.SketchClass):
    count = vsketch.Param(3)
    margin = vsketch.Param(1.5, unit="cm")
    landscape = vsketch.Param(True)
    text = vsketch.Param("default")

    def draw(self, vsk):
        vsk.randomSeed(1234)  # must not affect the saved seed
        vsk.line(0, 0, self.margin, self.count)

    def finalize(self, vsk):
        pass
"""


def _save_and_read_source(sketch_path, name, *args):
    res = CliRunner().invoke(
        cli,
        ["save", "--name", name, "--destination", str(sketch_path.parent), *args]
        + [str(sketch_path)],
    )
    assert res.exit_code == 0, res.output
    (svg_path,) = sketch_path.parent.glob(f"{name}*.svg")
    return ET.parse(svg_path).findtext(".//{http://purl.org/dc/elements/1.1/}source")


def test_vsk_save_stores_params_usable_as_config(tmp_path):
    sketch_path = tmp_path / "sketch_params.py"
    sketch_path.write_text(SKETCH)
    config_path = tmp_path / "input.json"
    config_path.write_text(json.dumps({"text": 'it\'s "<é>" & co', "landscape": False}))

    source = _save_and_read_source(
        sketch_path, "first", "--config", str(config_path), "--seed", "42", "-p", "count", "5"
    )
    assert json.loads(source) == {
        "__seed__": 42,
        "count": 5,
        "margin": 1.5,
        "landscape": False,
        "text": 'it\'s "<é>" & co',
    }

    saved_config_path = tmp_path / "saved.json"
    saved_config_path.write_text(source)
    assert (
        _save_and_read_source(sketch_path, "second", "--config", str(saved_config_path))
        == source
    )


def test_params_to_json_accepts_numpy_values():
    assert json.loads(params_to_json({"count": np.int64(3)}, 0)) == {
        "__seed__": 0,
        "count": "3",
    }
