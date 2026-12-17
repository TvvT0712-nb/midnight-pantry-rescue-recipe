import tempfile
import unittest
from pathlib import Path

import main


class CardTests(unittest.TestCase):
    def test_length_in_target_band(self):
        self.assertGreaterEqual(len(main.CARD), 600)
        self.assertLessEqual(len(main.CARD), 950)
        self.assertLessEqual(len(main.CARD), 1000)

    def test_multiline_scannable_layout(self):
        lines = [line for line in main.CARD.splitlines() if line.strip()]
        self.assertGreaterEqual(len(lines), 8)

    def test_exact_ratio_and_quantities(self):
        self.assertIn("3:2:1:1", main.CARD)
        for token in ("100g spaghetti", "80g frozen peas", "3 Tbsp peanut butter",
                      "2 Tbsp soy sauce", "1 Tbsp rice vinegar",
                      "1 Tbsp chili crisp", "120ml"):
            self.assertIn(token, main.CARD)

    def test_numbered_method_in_order(self):
        positions = [main.CARD.index(f"\n{n}. ") for n in (1, 2, 3, 4)]
        self.assertEqual(positions, sorted(positions))

    def test_one_pro_tip_and_swaps(self):
        self.assertEqual(main.CARD.count("Pro tip:"), 1)
        self.assertIn("Swaps:", main.CARD)

    def test_timing_is_packet_relative(self):
        self.assertIn("2 min left (packet time)", main.CARD)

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
