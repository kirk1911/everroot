import sys

from PySide6.QtWidgets import QApplication, QMainWindow


def create_main_window() -> QMainWindow:
    window = QMainWindow()
    window.setWindowTitle("EVERROOT")
    window.resize(800, 600)
    return window


def run_app() -> int:
    app = QApplication.instance() or QApplication(sys.argv)
    window = create_main_window()
    window.show()
    return app.exec()
