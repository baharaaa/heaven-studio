
"""Application dashboard."""

from PySide6.QtCore import Signal, Qt
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QGridLayout,
    QLabel,
    QPushButton,
    QFrame,
)


class Dashboard(QWidget):

    page_requested = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 24, 30, 24)
        layout.setSpacing(16)

        breadcrumb = QLabel("WORKSPACE / OVERVIEW")
        breadcrumb.setObjectName("sectionLabel")

        title = QLabel("Welcome to Heaven Studio")
        title.setObjectName("pageTitle")

        subtitle = QLabel(
            "Your complete professional subtitle workspace."
        )
        subtitle.setObjectName("mutedText")

        layout.addWidget(breadcrumb)
        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addSpacing(10)

        modules = [
            ("Subtitle Editor", "Edit and synchronize subtitles"),
            ("Translation", "Intelligent subtitle translation"),
            ("Quality Control", "Detect and review subtitle errors"),
            ("Smart Compare", "Compare subtitle translations"),
            ("Vision OCR", "Extract text from images and video"),
            ("Transcription", "Convert speech into subtitles"),
            ("Media Studio", "Audio and video processing"),
            ("Toolbox", "Advanced subtitle utilities"),
        ]

        grid = QGridLayout()
        grid.setSpacing(14)

        for index, (name, description) in enumerate(modules):

            card = QPushButton(
                f"{name}\n\n{description}"
            )

            card.setObjectName("moduleCard")
            card.setMinimumHeight(110)
            card.setCursor(Qt.CursorShape.PointingHandCursor)

            card.clicked.connect(
                lambda checked=False, page=name:
                self.page_requested.emit(page)
            )

            grid.addWidget(
                card,
                index // 2,
                index % 2,
            )

        layout.addLayout(grid)

        recent = QFrame()
        recent.setObjectName("panel")

        recent_layout = QVBoxLayout(recent)
        recent_layout.setContentsMargins(20, 16, 20, 16)

        recent_title = QLabel("Recent Projects")
        recent_title.setObjectName("panelTitle")

        empty = QLabel("No recent projects")
        empty.setObjectName("mutedText")
        empty.setAlignment(Qt.AlignmentFlag.AlignCenter)

        recent_layout.addWidget(recent_title)
        recent_layout.addSpacing(14)
        recent_layout.addWidget(empty)
        recent_layout.addSpacing(14)

        layout.addWidget(recent)
        layout.addStretch()
