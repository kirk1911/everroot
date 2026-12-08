import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtWidgets import QApplication

from src.app import create_main_window


def test_main_window_title():
    app = QApplication.instance() or QApplication([])
    window = create_main_window()

    assert window.windowTitle() == "EVERROOT"

