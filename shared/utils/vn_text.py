"""Normalization for comparing Vietnamese search terms and subtitle text."""
import unicodedata


def normalize_vn(text: str) -> str:
    """Keep meaningful Vietnamese diacritics while folding case and whitespace."""
    return ' '.join(unicodedata.normalize('NFC', text.casefold()).split())
