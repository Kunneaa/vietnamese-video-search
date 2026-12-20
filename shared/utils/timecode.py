"""Parse elapsed video timestamps and subtitle cues without rounding to seconds."""
import re

_CLOCK = re.compile(r"(?:(?P<hour>[0-9]{1,6}):)?(?P<minute>[0-5]?[0-9]):(?P<second>[0-5][0-9])(?:[.,](?P<frac>[0-9]{1,3}))?")


def to_seconds(timecode: str) -> float:
    """Convert [HH:]MM:SS[.mmm] or the corresponding SRT spelling."""
    match = _CLOCK.fullmatch(timecode.strip())
    if not match:
        raise ValueError("Expected [HH:]MM:SS with optional milliseconds")
    return (3600 * int(match['hour'] or 0)
            + 60 * int(match['minute']) + int(match['second'])
            + int((match['frac'] or '').ljust(3, '0')) / 1000)
