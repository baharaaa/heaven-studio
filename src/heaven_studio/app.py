
"""Application initialization."""

import sys

from PySide6.QtWidgets import QApplication

from heaven_studio import __app_name__, __version__
from heaven_studio.ui.main_window import MainWindow


def run() -> int:
    app = QApplication(sys.argv)

    app.setApplicationName(__app_name__)
    app.setApplicationVersion(__version__)
    app.setOrganizationName("Heaven Studio")
    app.setStyle("Fusion")

    window = MainWindow()
    window.show()

    return app.exec()
