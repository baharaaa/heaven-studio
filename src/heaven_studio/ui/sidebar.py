
"""Main application navigation sidebar."""

from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QButtonGroup,
)


NAVIGATION = {
    "Dashboard": "Workspace overview",
    "Projects": "Manage subtitle projects",
    "Subtitle Editor": "Edit subtitle files",
    "Translation": "Translate subtitles",
    "Quality Control": "Check subtitle quality",
    "Smart Compare": "Compare subtitle files",
    "Glossary": "Manage terminology",
    "Vision OCR": "Extract text from images",
    "Transcription": "Convert speech to text",
    "Media Studio": "Audio and video processing",
    "Toolbox": "Subtitle utilities",
    "Team": "Manage collaboration",
    "Settings": "Application preferences",
}


class Sidebar(QWidget):

    page_changed = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setObjectName("sidebar")
        self.setFixedWidth(220)

        self.buttons = {}

        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 20, 12, 16)
        layout.setSpacing(5)

        brand = QLabel("HEAVEN")
        brand.setObjectName("sidebarBrand")

        subtitle = QLabel("S T U D I O")
        subtitle.setObjectName("sidebarSubtitle")

        layout.addWidget(brand)
        layout.addWidget(subtitle)
        layout.addSpacing(22)

        self.group = QButtonGroup(self)
        self.group.setExclusive(True)

        for index, name in enumerate(NAVIGATION):

            if index in (0, 7):
                section = QLabel(
                    "WORKSPACE" if index == 0
                    else "UTILITIES"
                )
                section.setObjectName("sectionLabel")
                layout.addSpacing(8)
                layout.addWidget(section)

            button = QPushButton(name)
            button.setObjectName("navButton")
            button.setCheckable(True)
            button.setMinimumHeight(36)

            button.clicked.connect(
                lambda checked=False, page=name:
                self.page_changed.emit(page)
            )

            self.group.addButton(button)
            self.buttons[name] = button
            layout.addWidget(button)

        layout.addStretch()

        version = QLabel("Heaven Studio 0.1.0")
        version.setObjectName("mutedText")
        layout.addWidget(version)

        self.select_page("Dashboard")

    def select_page(self, name):
        if name in self.buttons:
            self.buttons[name].setChecked(True)
