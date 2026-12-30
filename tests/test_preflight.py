import unittest
from pathlib import Path

from webvtt_preflight import scan


class TimingTests(unittest.TestCase):
    def test_ordering_examples(self):
        examples = Path(__file__).resolve().parents[1] / "examples"
        overlap = (examples / "overlap.vtt").read_text(encoding="utf-8")
        unordered = (examples / "out-of-order.vtt").read_text(encoding="utf-8")
        self.assertEqual(scan(overlap), [])
        self.assertEqual(scan(unordered), [{"line": 6, "code": "out_of_order"}])

    def test_bom_crlf_preamble_and_overlapping_captions_are_allowed(self):
        contents = (
            "\ufeffWEBVTT English\r\n\r\nNOTE example\r\ncomment\r\n\r\n"
            "one\r\n00:01.000 --> 00:04.000 align:start\r\nfirst\r\n\r\n"
            "00:02.000 --> 00:05.000\r\nsecond\r\n"
        )
        self.assertEqual(scan(contents), [])

    def test_finds_timestamp_syntax_duration_and_order(self):
        contents = (
            "WEBVTT\n\n00:03.000 --> 00:04.000\nA\n\n"
            "cue\n00:02.000 --> 00:02.000\nB\n\n"
            "00:61.000 --> 00:03.000\nC\n"
        )
        self.assertEqual(scan(contents), [
            {"line": 7, "code": "nonpositive_duration"},
            {"line": 7, "code": "out_of_order"},
            {"line": 10, "code": "bad_timestamp"},
        ])

    def test_cue_setting_syntax_is_outside_scope_but_arrow_whitespace_matters(self):
        self.assertEqual(scan("WEBVTT\n\n00:00.000-->00:02.000\nhi"),
                         [{"line": 3, "code": "bad_timing"}])

    def test_other_findings_and_optional_empty_policy(self):
        contents = (
            "WEBVTT\n\na\n00:00:00.000 --> 00:01.000\n\n"
            "a\n00:01.000 --> 00:02.000\ntext\n\n"
            "STYLE\n::cue { color: white; }\n"
        )
        self.assertEqual(scan(contents, require_text=True), [
            {"line": 4, "code": "empty_cue"},
            {"line": 6, "code": "duplicate_identifier"},
            {"line": 10, "code": "late_preamble"},
        ])
        self.assertNotIn("empty_cue", [entry["code"] for entry in scan(contents)])

    def test_requires_header_and_separator(self):
        for contents in ("", "WEBVTTbroken\n", "WEBVTT has --> arrow\n", "WEBVTT\n00:01.000"):
            with self.subTest(contents=contents), self.assertRaises(ValueError):
                scan(contents)
