import unittest
from speech_annotator import validate_annotation, word_error_rate

class SpeechAnnotationTests(unittest.TestCase):
    def good(self):
        return {"transcript":"hello there", "start_seconds":0, "end_seconds":2,
                "speaker":"Speaker 1", "confidence":4}

    def test_valid_annotation_has_no_errors(self):
        self.assertEqual(validate_annotation(self.good(), 3), [])

    def test_reversed_timestamps_are_rejected(self):
        item = self.good()
        item["start_seconds"], item["end_seconds"] = 2, 1
        self.assertTrue(any("Timestamps" in e for e in validate_annotation(item, 3)))

    def test_timestamp_beyond_audio_is_rejected(self):
        item = self.good()
        item["end_seconds"] = 4
        self.assertTrue(validate_annotation(item, 3))

    def test_wer_exact_match_is_zero(self):
        self.assertEqual(word_error_rate("a short sentence", "a short sentence"), 0.0)

    def test_wer_detects_substitution(self):
        self.assertAlmostEqual(word_error_rate("a short sentence", "a brief sentence"), 1/3)

if __name__ == "__main__":
    unittest.main()
