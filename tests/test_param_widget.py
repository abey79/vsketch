import math
import os

import pytest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtWidgets import QApplication

import vsketch
from vsketch_cli.param_widget import FloatParamWidget


@pytest.fixture(scope="module", autouse=True)
def qapp():
    yield QApplication.instance() or QApplication([])


@pytest.mark.parametrize(
    ["param", "decimals"],
    [
        (vsketch.Param(0.3), 2),
        (vsketch.Param(0.3, 0.001), 4),
        (vsketch.Param(0.0, 0.0, 0.001), 4),
        (vsketch.Param(0.3, 0.001, decimals=1), 1),  # explicit decimals are respected
        (vsketch.Param(0.0, -math.pi, math.pi), 1),  # no need to display all the digits
        (vsketch.Param(1.0, 0.0, math.inf), 1),
    ],
)
def test_float_param_widget_decimals(param, decimals):
    assert FloatParamWidget(param).decimals() == decimals


@pytest.mark.parametrize(
    ["param", "value", "displayed", "actual"],
    [
        (vsketch.Param(0.3, min_value=0.001), 0.0, 0.001, 0.001),
        (vsketch.Param(-0.3, max_value=-0.001), 0.0, -0.001, -0.001),
        # the display may be rounded, but the sketch must never get an out-of-bounds value
        (vsketch.Param(0.3, min_value=0.049, decimals=1), 0.0, 0.0, 0.049),
        (vsketch.Param(1.0, max_value=math.pi), 5.0, 3.1, 3.1),
        (vsketch.Param(1.0, min_value=1 / 3), 0.0, 0.33, 1 / 3),
    ],
)
def test_float_param_widget_bounds(param, value, displayed, actual):
    widget = FloatParamWidget(param)
    widget.setValue(value)
    assert widget.value() == displayed
    assert param.value == actual
