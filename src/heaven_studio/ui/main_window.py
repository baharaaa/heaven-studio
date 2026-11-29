
"""Main application window."""

from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QLabel,
    QStatusBar,
)

from heaven_studio import __app_name__, __version__


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle(
            f"{__app_name__} — v{__version__}"
        )

        self.resize(1280, 800)
        self.setMinimumSize(960, 600)

        self.load_theme()
        self.setup_ui()

    def load_theme(self):
        theme_path = (
            Path(__file__).resolve().parent.parent
            / "resources"
            / "themes"
            / "dark.qss"
        )

        if theme_path.exists():
            self.setStyleSheet(
                theme_path.read_text(encoding="utf-8")
            )

    def setup_ui(self):
        central_widget = QWidget()
        layout = QVBoxLayout(central_widget)

        title = QLabel("HEAVEN STUDIO")
        title.setObjectName("mainTitle")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        subtitle = QLabel(
            "Translate. Edit. Create."
        )
        subtitle.setObjectName("subtitle")
        subtitle.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        description = QLabel(
            "Professional Subtitle Workspace"
        )
        description.setObjectName("description")
        description.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        layout.addStretch()
        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addWidget(description)
        layout.addStretch()

        self.setCentralWidget(central_widget)

        status_bar = QStatusBar()
        status_bar.showMessage(
            f"Ready | Heaven Studio v{__version__}"
        )

        self.setStatusBar(status_bar)
