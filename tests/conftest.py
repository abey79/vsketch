import pathlib
import re
import shutil
from collections.abc import Callable

import numpy as np
import pytest
import vpype as vp

import vsketch

SNAPSHOT_DIR = pathlib.Path(__file__).parent / "snapshots"
SNAPSHOT_REPORT_DIR = pathlib.Path(__file__).parent.parent / "test_report_snapshots"

# In CSS pixels, for any coordinate. Leaves room for rounding, but not for visible changes.
MAX_COORDINATE_DIFF = 0.01


@pytest.fixture
def vsk():
    return vsketch.Vsketch()


###########################
# allow @pytest.mark.slow #
###########################


def pytest_addoption(parser):
    parser.addoption("--runslow", action="store_true", default=False, help="run slow tests")
    parser.addoption(
        "--store-snapshots",
        action="store_true",
        help="Write the snapshots that are missing or do not match.",
    )


def pytest_configure(config):
    config.addinivalue_line("markers", "slow: mark test as slow to run")

    # snapshots reported by an earlier run may be outdated
    if not config.option.collectonly:
        shutil.rmtree(SNAPSHOT_REPORT_DIR, ignore_errors=True)


def pytest_collection_modifyitems(config, items):
    if config.getoption("--runslow"):
        # --runslow given in cli: do not skip slow tests
        return
    skip_slow = pytest.mark.skip(reason="need --runslow option to run")
    for item in items:
        if "slow" in item.keywords:
            item.add_marker(skip_slow)


####################
# snapshot support #
####################


def _snapshot_mismatch(path: pathlib.Path, ref_path: pathlib.Path) -> str | None:
    """Describe how the geometry of an SVG differs from its reference, if it does."""
    if not ref_path.exists():
        return "snapshot not found"

    doc, ref_doc = (
        vp.read_multilayer_svg(str(p), quantization=0.1, crop=False) for p in (path, ref_path)
    )
    if not np.allclose(doc.page_size, ref_doc.page_size, atol=MAX_COORDINATE_DIFF):
        return f"page size is {doc.page_size}, expected {ref_doc.page_size}"
    if doc.layers.keys() != ref_doc.layers.keys():
        return f"layers are {sorted(doc.layers)}, expected {sorted(ref_doc.layers)}"

    for layer_id, ref_layer in ref_doc.layers.items():
        layer = doc.layers[layer_id]
        pen_width = layer.property(vp.METADATA_FIELD_PEN_WIDTH)
        ref_pen_width = ref_layer.property(vp.METADATA_FIELD_PEN_WIDTH)
        if pen_width != pytest.approx(ref_pen_width):
            return f"layer {layer_id}: pen width is {pen_width}, expected {ref_pen_width}"
        if len(layer) != len(ref_layer):
            return f"layer {layer_id}: {len(layer)} paths, expected {len(ref_layer)}"
        for i, (line, ref_line) in enumerate(zip(layer, ref_layer, strict=True)):
            if len(line) != len(ref_line):
                return (
                    f"layer {layer_id}, path {i}: {len(line)} points, expected {len(ref_line)}"
                )
            diff = np.abs(line - ref_line).max()
            if diff > MAX_COORDINATE_DIFF:
                return f"layer {layer_id}, path {i}: points are off by up to {diff:.4f}px"
    return None


@pytest.fixture
def assert_snapshot(
    request: pytest.FixtureRequest, tmp_path: pathlib.Path
) -> Callable[[vsketch.Vsketch], None]:
    """Compare the geometry of a sketch to a stored snapshot.

    The order of the paths and of their points matters, but not the colors and other metadata.
    Use it once per test, as the snapshot is named after the test.

    Use `just test --store-snapshots` to save the snapshots that are missing or do not match,
    and review them before committing: they are regular SVG files.
    """
    name = re.sub(r"[^\w-]+", "-", request.node.name).strip("-") + ".svg"
    ref_path = SNAPSHOT_DIR / name

    def _assert_snapshot(vsk: vsketch.Vsketch) -> None:
        # SVG files cannot represent these, so they would be missed
        for layer in vsk.document.layers.values():
            assert all(np.isfinite(line).all() for line in layer), "non-finite coordinates"

        path = tmp_path / name
        vsk.save(str(path))

        mismatch = _snapshot_mismatch(path, ref_path)
        if mismatch is None:
            return

        store = request.config.getoption("--store-snapshots")
        output_path = ref_path if store else SNAPSHOT_REPORT_DIR / name
        output_path.parent.mkdir(exist_ok=True)
        # the metadata would needlessly change each time
        svg = re.sub(r"\s*<dc:(source|date)>.*?</dc:\1>", "", path.read_text("utf-8"))
        output_path.write_text(svg, "utf-8", newline="\n")

        if store:
            pytest.skip(f"stored {name} ({mismatch})")
        pytest.fail(f"{name}: {mismatch} (actual output saved to {output_path})")

    return _assert_snapshot
