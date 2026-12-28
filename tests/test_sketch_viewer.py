import os

import pytest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtGui import QColor, QPalette
from PySide6.QtWidgets import QApplication

from vsketch_cli.sketch_viewer import SideBarWidget, StatusLabel


@pytest.fixture
def qapp():
    app = QApplication.instance()
    if not isinstance(app, QApplication):
        app = QApplication([])
    original = app.palette()
    yield app
    app.setPalette(original)


@pytest.fixture
def set_theme(qapp):
    def _set_theme(palette):
        qapp.setPalette(palette)
        qapp.processEvents()  # widgets are updated by the event loop

    return _set_theme


def test_like_button_follows_theme(set_theme, tmp_path):
    light, dark = QPalette(QColor("#ececec")), QPalette(QColor("#323232"))

    set_theme(light)
    sidebar = SideBarWidget(tmp_path)
    sidebar.like_btn.setEnabled(True)
    sidebar.show()

    for palette in (dark, light):
        set_theme(palette)
        for role in (QPalette.ColorRole.Button, QPalette.ColorRole.ButtonText):
            assert sidebar.like_btn.palette().color(role) == palette.color(role)

    sidebar.close()


def test_status_label_follows_theme(set_theme):
    light, dark = QPalette(QColor("#ececec")), QPalette(QColor("#323232"))

    set_theme(light)
    label = StatusLabel()
    label.show()

    for update_status in (label.succeeded, label.failed):
        set_theme(light)
        update_status()
        light_text = label.text()

        # the current status is updated when the theme changes...
        set_theme(dark)
        dark_text = label.text()
        assert dark_text != light_text

        # ...and new ones use the current theme
        update_status()
        assert label.text() == dark_text

        set_theme(light)
        assert label.text() == light_text

    label.loading()
    set_theme(dark)
    assert label.text() == "Loading..."
    label.close()
