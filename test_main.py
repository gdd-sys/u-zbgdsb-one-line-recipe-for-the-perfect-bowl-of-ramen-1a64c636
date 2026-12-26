import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import main


class EntryTests(unittest.TestCase):
    def test_exact_entry_and_length(self):
        self.assertEqual(main.ENTRY, 'Warm the bowl; whisk 2 tbsp soy, 1 tsp miso, 1 tsp sesame oil and grated garlic, add 450ml chicken stock simmered 10 min with ginger, 120g ramen boiled 90 sec, a 6-min egg, scallions and chili oil.')
        self.assertEqual(len(main.ENTRY), 197)
        self.assertLessEqual(len(main.ENTRY), 200)
        self.assertEqual(main.validate_entry(main.ENTRY), main.ENTRY)

    def test_required_beats(self):
        for beat in ['soy', 'miso', 'sesame oil', '450ml', 'chicken stock', '10 min', 'ginger', '120g', '90 sec', '6-min egg', 'scallions', 'chili oil']:
            self.assertIn(beat, main.ENTRY)
        self.assertTrue(all(c.isascii() for c in main.ENTRY))
        self.assertNotIn("\n", main.ENTRY)

    def test_rejects_bad_shapes(self):
        bad_entries = [
            "",
            "   ",
            "x" * 201,
            " " + main.ENTRY,
            main.ENTRY + " ",
            '"' + main.ENTRY + '"',
            main.ENTRY + "\nsecond line",
            "A vague slogan with none of the required detail.",
        ]
        for bad in bad_entries:
            with self.subTest(bad=bad[:60]):
                with self.assertRaises(ValueError):
                    main.validate_entry(bad)

    def test_shape_problems_are_named(self):
        # The refactored validator reports the fault, not just failure.
        with self.assertRaisesRegex(ValueError, "double spaces"):
            main.validate_entry(main.ENTRY.replace("Warm the", "Warm  the"))
        with self.assertRaisesRegex(ValueError, "leaves out"):
            main.validate_entry(main.ENTRY.replace("chili oil", "sesame seeds"))

    def test_output_path_honours_override(self):
        old = os.environ.get("MAKEFUN_OUTPUT_DIR")
        os.environ["MAKEFUN_OUTPUT_DIR"] = "/tmp/ramen-out"
        try:
            self.assertEqual(main.output_path(), "/tmp/ramen-out/entry.txt")
        finally:
            if old is None:
                del os.environ["MAKEFUN_OUTPUT_DIR"]
            else:
                os.environ["MAKEFUN_OUTPUT_DIR"] = old

    def test_write_and_readback_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "nested", "entry.txt")
            self.assertEqual(main.write_entry(path), main.ENTRY)
            with open(path, "rb") as handle:
                raw = handle.read()
            self.assertEqual(raw, main.ENTRY.encode("utf-8"))
            self.assertFalse(raw.endswith(b"\n"))


if __name__ == "__main__":
    unittest.main()
