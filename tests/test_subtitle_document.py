
"""Tests for the subtitle document engine."""

import pytest

from heaven_studio.core.subtitle.document import (
    SubtitleDocument,
)


def test_new_document():
    document = SubtitleDocument()

    assert document.count == 0
    assert document.modified is False
    assert document.filename == "Untitled.srt"


def test_add_subtitle():
    document = SubtitleDocument()

    document.add_event(
        start=1000,
        end=3000,
        text="Hello",
    )

    assert document.count == 1
    assert document.modified is True


def test_persian_text():
    document = SubtitleDocument()

    document.add_event(
        1000,
        3000,
        "حالت چطوره؟",
    )

    assert document.get_text(0) == "حالت چطوره؟"


def test_update_text():
    document = SubtitleDocument()
    document.add_event(text="Hello")

    document.update_text(0, "سلام")

    assert document.get_text(0) == "سلام"


def test_multiline_text():
    document = SubtitleDocument()
    document.add_event(text="Line 1\nLine 2")

    assert document.get_text(0) == "Line 1\nLine 2"


def test_update_timing():
    document = SubtitleDocument()
    document.add_event()

    document.update_timing(0, 2000, 5000)

    event = document.get_event(0)

    assert event.start == 2000
    assert event.end == 5000


def test_invalid_timing():
    document = SubtitleDocument()
    document.add_event()

    with pytest.raises(ValueError):
        document.update_timing(
            0, 5000, 1000
        )


def test_remove_subtitle():
    document = SubtitleDocument()

    document.add_event(text="First")
    document.add_event(text="Second")

    document.remove_event(0)

    assert document.count == 1
    assert document.get_text(0) == "Second"


def test_sort_subtitles():
    document = SubtitleDocument()

    document.add_event(5000, 7000, "Second")
    document.add_event(1000, 3000, "First")

    document.sort_events()

    assert document.get_text(0) == "First"


def test_save_and_load(tmp_path):
    path = tmp_path / "sample.srt"

    document = SubtitleDocument()

    document.add_event(
        1000,
        3000,
        "سلام، خوبی؟",
    )

    document.save(path)

    assert path.exists()
    assert document.modified is False

    loaded = SubtitleDocument()
    loaded.load(path)

    assert loaded.count == 1
    assert loaded.get_text(0) == "سلام، خوبی؟"

    event = loaded.get_event(0)

    assert event.start == 1000
    assert event.end == 3000


def test_missing_file(tmp_path):
    document = SubtitleDocument()

    with pytest.raises(FileNotFoundError):
        document.load(tmp_path / "missing.srt")


def test_clear_document():
    document = SubtitleDocument()
    document.add_event()

    document.clear()

    assert document.count == 0
    assert document.modified is True


def test_reset_document():
    document = SubtitleDocument()
    document.add_event()

    document.new()

    assert document.count == 0
    assert document.modified is False


def test_unsupported_format(tmp_path):
    path = tmp_path / "sample.xyz"
    path.write_text("Invalid", encoding="utf-8")

    document = SubtitleDocument()

    with pytest.raises(ValueError):
        document.load(path)


def test_save_without_path():
    document = SubtitleDocument()

    with pytest.raises(ValueError):
        document.save()
