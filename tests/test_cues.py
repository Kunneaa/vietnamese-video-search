import unittest
import unicodedata

from shared.cues import search_cues
from shared.utils.timecode import to_seconds
from shared.utils.vn_text import normalize_vn


class CueTest(unittest.TestCase):
    def test_subseconds(self):
        self.assertEqual(to_seconds("01:02:03,004"), 3723.004)
        self.assertEqual(to_seconds("3:04.5"), 184.5)
        self.assertEqual(to_seconds("00:00"), 0.0)

    def test_invalid(self):
        for s in ["", "0", "00:60", "60:00", "01:75:00", "02:02.0001", "2:3", "-1:00"]:
            with self.assertRaises(ValueError):
                to_seconds(s)

    def test_vietnamese(self):
        text = unicodedata.normalize("NFD", "Ở  Đà  Nẵng")
        self.assertEqual(normalize_vn(text), "ở đà nẵng")
        self.assertNotEqual(normalize_vn("má"), normalize_vn("ma"))
        cue = dict(text=text, start_ts="00:04.5", end_ts="00:05")
        self.assertEqual(list(search_cues([cue], "ĐÀ nẵng")), [(4.5, 5.0, text)])

    def test_range(self):
        with self.assertRaises(ValueError):
            list(search_cues([dict(text="x", start_ts="00:04", end_ts="00:04")], "x"))
        with self.assertRaises(ValueError):
            list(search_cues([], "  "))
