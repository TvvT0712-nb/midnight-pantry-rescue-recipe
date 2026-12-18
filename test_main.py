import tempfile
import unittest
from pathlib import Path

import main


class CardTests(unittest.TestCase):
    def test_length_in_target_band(self):
        self.assertGreaterEqual(len(main.CARD), 600)
        self.assertLessEqual(len(main.CARD), 950)
        self.assertLessEqual(len(main.CARD), main.MAX_CHARS)

    def test_multiline_scannable_layout(self):
        lines = [line for line in main.CARD.splitlines() if line.strip()]
        self.assertGreaterEqual(len(lines), 8)

    def test_exact_ratio_and_quantities(self):
        self.assertIn("3 eggs : 400g tomato : 200g rice", main.CARD)
        self.assertIn("sweet:salt = 4:1", main.CARD)
        for token in ("3 eggs", "1 Tbsp oil", "400g tin chopped tomatoes",
                      "2 tsp sugar", "1/2 tsp salt", "2 tsp soy sauce",
                      "200g microwave/cooked rice"):
            self.assertIn(token, main.CARD)

    def test_numbered_method_in_order(self):
        positions = [main.CARD.index(f"\n{n}. ") for n in (1, 2, 3)]
        self.assertEqual(positions, sorted(positions))

    def test_heat_and_timing_cues(self):
        for token in ("medium-high", "30-40 sec", "medium heat",
                      "4-5 min", "90 sec", "15 sec"):
            self.assertIn(token, main.CARD)

    def test_one_pro_tip_and_swaps(self):
        self.assertEqual(main.CARD.count("Pro tip:"), 1)
        self.assertIn("Swaps:", main.CARD)

    def test_write_is_deterministic(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "entry.txt"
            main.write_entry(out)
            first = out.read_bytes()
            main.write_entry(out)
            self.assertEqual(first, out.read_bytes())
            self.assertEqual(first.decode("utf-8"), main.CARD)


if __name__ == "__main__":
    unittest.main()
