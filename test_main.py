import os
import tempfile
import unittest

import main


class CardTests(unittest.TestCase):
    def test_length_within_brief_and_economical(self):
        self.assertGreaterEqual(len(main.CARD), 600)
        self.assertLessEqual(len(main.CARD), 890)  # brief cap is 1000; scan-fast target

    def test_required_elements_present(self):
        card = main.CARD
        for needle in ("Ratio:", "Pro tip:", "1.", "2.", "3.", "4."):
            self.assertIn(needle, card)
        # exact quantities for every ingredient class
        for needle in ("400g", "240g", "3 medium eggs", "2 tsp", "1 tsp", "1/2 tsp"):
            self.assertIn(needle, card)

    def test_multiline_and_no_padding_sections(self):
        self.assertGreaterEqual(main.CARD.count("\n"), 6)
        self.assertNotIn("Swaps:", main.CARD)
        self.assertNotIn("optional", main.CARD.lower())

    def test_write_entry_roundtrip(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "entry.txt")
            main.write_entry(path)
            with open(path, encoding="utf-8") as handle:
                self.assertEqual(handle.read(), main.CARD)


if __name__ == "__main__":
    unittest.main()
