
"""Core subtitle document management."""

from pathlib import Path

import pysubs2


SUPPORTED_FORMATS = {
    ".srt",
    ".ass",
    ".ssa",
    ".vtt",
}


class SubtitleDocument:
    """Manage subtitle documents independently of UI."""

    def __init__(self):
        self.subtitles = pysubs2.SSAFile()
        self.path: Path | None = None
        self.encoding = "utf-8"
        self.modified = False

    @property
    def count(self) -> int:
        return len(self.subtitles.events)

    @property
    def filename(self) -> str:
        if self.path is None:
            return "Untitled.srt"

        return self.path.name

    @property
    def events(self):
        return self.subtitles.events

    def new(self):
        """Create an empty subtitle document."""
        self.subtitles = pysubs2.SSAFile()
        self.path = None
        self.encoding = "utf-8"
        self.modified = False

    def load(self, path, encoding=None):
        """Load a subtitle file."""

        path = Path(path)

        if not path.is_file():
            raise FileNotFoundError(path)

        if path.suffix.lower() not in SUPPORTED_FORMATS:
            raise ValueError(
                "Unsupported subtitle format."
            )

        encodings = (
            [encoding]
            if encoding
            else ["utf-8-sig", "cp1256", "cp1252"]
        )

        last_error = None

        for selected_encoding in encodings:
            try:
                subtitles = pysubs2.load(
                    str(path),
                    encoding=selected_encoding,
                )

                self.subtitles = subtitles
                self.path = path
                self.encoding = selected_encoding
                self.modified = False

                return

            except UnicodeError as error:
                last_error = error

        raise ValueError(
            "Unable to decode subtitle file."
        ) from last_error

    def save(self, path=None):
        """Save the current subtitle document."""

        target = Path(path) if path else self.path

        if target is None:
            raise ValueError(
                "No output file selected."
            )

        if target.suffix.lower() not in SUPPORTED_FORMATS:
            raise ValueError(
                "Unsupported output format."
            )

        self.subtitles.save(
            str(target),
            encoding="utf-8",
        )

        self.path = target
        self.encoding = "utf-8"
        self.modified = False

    def get_event(self, index: int):
        return self.events[index]

    def get_text(self, index: int) -> str:
        text = self.events[index].text

        return (
            text.replace(r"\N", "\n")
            .replace(r"\n", "\n")
        )

    def update_text(self, index: int, text: str):
        """Update subtitle text."""

        normalized = (
            text.replace("\r\n", "\n")
            .replace("\r", "\n")
            .replace("\n", r"\N")
        )

        event = self.events[index]

        if event.text != normalized:
            event.text = normalized
            self.modified = True

    def update_timing(
        self,
        index: int,
        start: int,
        end: int,
    ):
        """Update subtitle start and end times."""

        if start < 0 or end <= start:
            raise ValueError(
                "Invalid subtitle timing."
            )

        event = self.events[index]

        if event.start != start or event.end != end:
            event.start = start
            event.end = end
            self.modified = True

    def add_event(
        self,
        start: int = 0,
        end: int = 2000,
        text: str = "",
        index: int | None = None,
    ):
        """Insert a new subtitle event."""

        if start < 0 or end <= start:
            raise ValueError(
                "Invalid subtitle timing."
            )

        normalized = (
            text.replace("\r\n", "\n")
            .replace("\r", "\n")
            .replace("\n", r"\N")
        )

        event = pysubs2.SSAEvent(
            start=start,
            end=end,
            text=normalized,
        )

        if index is None:
            self.events.append(event)
        else:
            self.events.insert(index, event)

        self.modified = True

        return event

    def remove_event(self, index: int):
        """Remove a subtitle event."""
        del self.events[index]
        self.modified = True

    def sort_events(self):
        """Sort subtitles chronologically."""
        self.events.sort(
            key=lambda event: (
                event.start,
                event.end,
            )
        )
        self.modified = True

    def clear(self):
        """Remove all subtitle events."""
        self.events.clear()
        self.modified = True
