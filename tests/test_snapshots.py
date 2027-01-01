"""Compare small scenes to snapshots (see the `assert_snapshot` fixture)."""

import numpy as np
import pytest
from shapely.geometry import Polygon

POLYGON_WITH_HOLE = Polygon(
    [(0, 0), (4, -1), (4, 3), (2, 2), (0, 3)],
    holes=[[(1, 0.5), (2, 0.5), (2, 1.5), (1, 1.5)]],
)


@pytest.fixture
def vsk(vsk):
    vsk.size("12x6cm", center=False)
    vsk.scale("cm")
    vsk.translate(1, 2)
    return vsk


@pytest.mark.parametrize("stroke", [True, False])
def test_fill(vsk, assert_snapshot, stroke):
    if not stroke:
        vsk.noStroke()
    vsk.fill(2)
    vsk.penWidth("1mm", 2)
    vsk.geometry(POLYGON_WITH_HOLE)
    vsk.circle(6, 1, 2)
    with vsk.pushMatrix():
        vsk.translate(9, 1)
        vsk.rotate(30, degrees=True)
        vsk.rect(0, 0, 2, 1, mode="center")
    assert_snapshot(vsk)


@pytest.mark.parametrize("join_style", ["round", "bevel", "mitre"])
def test_stroke_weight(vsk, assert_snapshot, join_style):
    vsk.penWidth("0.5mm")
    vsk.strokeWeight(5)
    vsk.strokeJoin(join_style)
    vsk.geometry(POLYGON_WITH_HOLE)
    vsk.triangle(5, 0, 7, 3, 8, 0)
    vsk.line(9, 0, 10, 3)
    assert_snapshot(vsk)


@pytest.mark.parametrize("op", ["union", "difference", "intersection", "symmetric_difference"])
def test_shape(vsk, assert_snapshot, op):
    shape = vsk.createShape()
    shape.square(0, 0, 2)
    shape.circle(2, 1, 2, op=op)
    shape.line(-0.5, 0.5, 3.5, 1.5)
    shape.point(0.5, 1.5)
    shape.point(1.5, 1.2)
    shape.point(3.3, 0.3)

    vsk.shape(shape)
    vsk.translate(5, 0)
    vsk.fill(2)
    vsk.penWidth("1mm", 2)
    vsk.shape(shape)  # filling masks lines and points
    assert_snapshot(vsk)


def test_curves(vsk, assert_snapshot):
    vsk.detail("0.5mm")
    vsk.bezier(0, 0, 1, 3, 2, -2, 3, 1)
    vsk.arc(5, 1, 2, 3, 0, 240, degrees=True, close="pie")
    vsk.ellipse(8, 1, 1, 3)
    assert_snapshot(vsk)


def test_noise(vsk, assert_snapshot):
    vsk.noiseSeed(1)
    x = np.linspace(0, 10, 50)
    for i, y in enumerate(vsk.noise(np.arange(4), x)):
        vsk.polygon(x, y + 0.5 * i)
    assert_snapshot(vsk)
