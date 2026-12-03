import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import review_complaint_analysis as m
class ReviewTests(unittest.TestCase):
    def test_themes_and_a_staff_draft(self):
        result = m.analyze([
            {"id": "r1", "text": "The transfer was slow"},
            {"id": "r2", "text": "Helpful staff but expensive"},
            {"id": "r3", "text": "Easy to find"},
        ])
        self.assertEqual(result["groups"]["wait"], ["r1"])
        self.assertEqual(result["groups"]["price"], ["r2"])
        self.assertEqual(result["groups"]["staff"], ["r2"])
        self.assertEqual(result["other"], ["r3"])
        self.assertIn("staff member should review", result["drafts"][0]["draft"])

    def test_an_empty_batch_is_rejected(self):
        with self.assertRaises(ValueError):
            m.analyze([])
