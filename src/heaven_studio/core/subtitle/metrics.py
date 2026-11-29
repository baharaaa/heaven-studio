
"""Subtitle timing and readability metrics."""

import re
import unicodedata


def duration_ms(start: int, end: int) -> int:
    """Return subtitle duration in milliseconds."""
    return max(0, end - start)


def duration_seconds(start: int, end: int) -> float:
    """Return subtitle duration in seconds."""
    return duration_ms(start, end) / 1000


def clean_text(text: str) -> str:
    """Remove common subtitle formatting tags."""
    text = re.sub(r"<[^>]*>", "", text)
    text = re.sub(r"\{\\[^}]*\}", "", text)
    text = text.replace(r"\N", "\n")
    text = text.replace(r"\n", "\n")
    return text


def character_count(
    text: str,
    include_spaces: bool = True,
) -> int:
    """Count visible subtitle characters."""
    text = clean_text(text)

    count = 0

    for char in text:
        if char in "\r\n":
            continue

        if unicodedata.category(char) in {
            "Cf", "Cc", "Mn", "Me"
        }:
            continue

        if not include_spaces and char.isspace():
            continue

        count += 1

    return count


def characters_per_second(
    text: str,
    start: int,
    end: int,
) -> float:
    """Calculate subtitle reading speed."""
    duration = duration_seconds(start, end)

    if duration <= 0:
        return 0.0

    return round(
        character_count(text) / duration,
        2,
    )


def format_timestamp(milliseconds: int) -> str:
    """Convert milliseconds to SRT timestamp."""
    milliseconds = max(0, milliseconds)

    hours, remainder = divmod(
        milliseconds, 3_600_000
    )

    minutes, remainder = divmod(
        remainder, 60_000
    )

    seconds, millis = divmod(
        remainder, 1000
    )

    return (
        f"{hours:02d}:{minutes:02d}:"
        f"{seconds:02d},{millis:03d}"
    )
