"""Offline subtitle matching for review before indexing a video."""
from .utils.timecode import to_seconds
from .utils.vn_text import normalize_vn


def search_cues(rows, query):
    """Yield matching time ranges in source order, preserving original display text."""
    needle = normalize_vn(query)
    if not needle:
        raise ValueError("A nonempty query is required")
    for row in rows:
        start = to_seconds(row['start_ts'])
        end = to_seconds(row['end_ts'])
        if end <= start:
            raise ValueError("A cue must end after it starts")
        if needle in normalize_vn(row['text']):
            yield start, end, row['text']
