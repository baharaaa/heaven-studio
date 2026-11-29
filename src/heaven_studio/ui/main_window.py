
"""Main application window and page navigation."""

from pathlib import Path

from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QLabel,
    QStatusBar,
    QStackedWidget,
    QScrollArea,
)

from heaven_studio import __app_name__, __version__
from heaven_studio.ui.sidebar import Sidebar, NAVIGATION
from heaven_studio.ui.dashboard import Dashboard


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle(
            f"{__app_name__} — v{__version__}"
        )

        self.resize(1280, 850)
        self.setMinimumSize(960, 600)

        self.pages = {}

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

        central = QWidget()
        layout = QHBoxLayout(central)

        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        self.sidebar = Sidebar()
        self.sidebar.page_changed.connect(self.open_page)

        self.stack = QStackedWidget()

        dashboard = Dashboard()
        dashboard.page_requested.connect(self.open_page)

        self.add_page("Dashboard", dashboard)

        for name, description in NAVIGATION.items():

            if name == "Dashboard":
                continue

            page = self.create_placeholder(
                name,
                description,
            )

            self.add_page(name, page)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setWidget(self.sidebar)

        scroll.setFixedWidth(240)
        scroll.setHorizontalScrollBarPolicy(
            self.sidebar_scroll_policy()
        )

        layout.addWidget(scroll)
        layout.addWidget(self.stack, 1)

        self.setCentralWidget(central)

        self.status = QStatusBar()
        self.setStatusBar(self.status)

        self.open_page("Dashboard")

    def sidebar_scroll_policy(self):
        from PySide6.QtCore import Qt
        return Qt.ScrollBarPolicy.ScrollBarAlwaysOff

    def add_page(self, name, widget):

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setWidget(widget)

        self.pages[name] = scroll
        self.stack.addWidget(scroll)

    def create_placeholder(self, name, description):

        page = QWidget()
        layout = QVBoxLayout(page)

        layout.setContentsMargins(30, 24, 30, 24)

        title = QLabel(name)
        title.setObjectName("pageTitle")

        subtitle = QLabel(description)
        subtitle.setObjectName("mutedText")

        message = QLabel(
            "This module is under development."
        )
        message.setObjectName("developmentLabel")

        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addSpacing(30)
        layout.addWidget(message)
        layout.addStretch()

        return page

    def open_page(self, name):

        if name not in self.pages:
            return

        self.stack.setCurrentWidget(
            self.pages[name]
        )

        self.sidebar.select_page(name)

        self.status.showMessage(
            f"Ready  |  {name}  |  Local Mode"
            f"  |  v{__version__}"
        )
