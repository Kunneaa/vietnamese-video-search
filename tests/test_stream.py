import io
import json
import unittest
from shared.search_subtitles import run


class StreamTest(unittest.TestCase):
    def test_preserve(self):
        cue = json.dumps(dict(start_ts="00:01,020", end_ts="00:03", text="Hà Nội"))
        out = io.StringIO()
        run("hà", [cue], out)
        self.assertEqual(json.loads(out.getvalue()), dict(start=1.02, end=3.0, text="Hà Nội"))
        empty = io.StringIO()
        run("ha", [cue], empty)
        self.assertEqual(empty.getvalue(), "")

    def test_bad_input(self):
        for raw in ("", "[]", "{}", "null", '{"text":42}'):
            with self.assertRaisesRegex(ValueError, "line 1"):
                run("x", [raw], io.StringIO())
