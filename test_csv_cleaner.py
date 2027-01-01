"""Tests for csv_cleaner.py — run with: python3 -m unittest test_csv_cleaner -v"""

import unittest

from csv_cleaner import clean, normalize_header


class NormalizeHeaderTests(unittest.TestCase):
    def test_messy_header_becomes_snake_case(self):
        self.assertEqual(normalize_header(" Customer Name ", 0), "customer_name")

    def test_blank_header_gets_column_name(self):
        self.assertEqual(normalize_header("  ", 2), "column_3")

    def test_symbols_are_removed(self):
        self.assertEqual(normalize_header("Price (PKR)!", 0), "price_pkr")


class CleanTests(unittest.TestCase):
    def test_trims_spaces_and_removes_duplicates_and_blank_rows(self):
        rows = [
            [" Name ", " City "],
            [" Ali ", " Lahore "],
            ["Ali", "Lahore"],
            ["", ""],
            ["Sara", "Karachi"],
        ]
        cleaned, stats = clean(rows)
        self.assertEqual(cleaned, [["name", "city"],
                                   ["Ali", "Lahore"],
                                   ["Sara", "Karachi"]])
        self.assertEqual(stats["input_rows"], 4)
        self.assertEqual(stats["empty_removed"], 1)
        self.assertEqual(stats["duplicates_removed"], 1)
        self.assertEqual(stats["output_rows"], 2)

    def test_repeated_headers_are_numbered(self):
        cleaned, _ = clean([["Phone", "Phone"], ["0300", "0321"]])
        self.assertEqual(cleaned[0], ["phone", "phone_2"])

    def test_keep_headers_leaves_names_alone(self):
        cleaned, _ = clean([[" Customer Name "], ["Ali"]], keep_headers=True)
        self.assertEqual(cleaned[0], ["Customer Name"])

    def test_drop_empty_columns(self):
        rows = [["name", "notes", "city"],
                ["Ali", "", "Lahore"],
                ["Sara", "", "Karachi"]]
        cleaned, stats = clean(rows, drop_empty_cols=True)
        self.assertEqual(cleaned, [["name", "city"],
                                   ["Ali", "Lahore"],
                                   ["Sara", "Karachi"]])
        self.assertEqual(stats["empty_cols_removed"], 1)

    def test_short_rows_are_padded(self):
        cleaned, _ = clean([["name", "city", "phone"], ["Ali", "Lahore"]])
        self.assertEqual(cleaned[1], ["Ali", "Lahore", ""])

    def test_empty_input(self):
        cleaned, stats = clean([])
        self.assertEqual(cleaned, [])
        self.assertEqual(stats["output_rows"], 0)


if __name__ == "__main__":
    unittest.main()
