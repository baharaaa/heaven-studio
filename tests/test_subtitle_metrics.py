
"""Tests for subtitle readability metrics."""

from heaven_studio.core.subtitle.metrics import (
    duration_ms,
    duration_seconds,
    character_count,
    characters_per_second,
    format_timestamp,
)


def test_duration_ms():
    assert duration_ms(1000, 3500) == 2500


def test_duration_seconds():
    assert duration_seconds(1000, 3500) == 2.5


def test_invalid_duration():
    assert duration_ms(5000, 1000) == 0


def test_character_count():
    assert character_count("Hello") == 5


def test_persian_zero_width_non_joiner():
    assert character_count("می‌روم") == 5


def test_formatting_tags():
    assert character_count("<i>Hello</i>") == 5


def test_multiline_text():
    assert character_count("Hi\nBye") == 5


def test_ass_line_break():
    assert character_count(r"Hi\NBye") == 5


def test_reading_speed():
    assert characters_per_second(
        "Hello", 0, 1000
    ) == 5.0


def test_zero_duration():
    assert characters_per_second(
        "Hello", 1000, 1000
    ) == 0.0


def test_timestamp():
    assert (
        format_timestamp(3723456)
        == "01:02:03,456"
    )
