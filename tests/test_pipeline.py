
import unittest
import csv
from pathlib import Path
from pipeline import extract_data, transform_data, load_data, run_pipeline


class TestPipeline(unittest.TestCase):

    # Test 1: Extract data from the CSV
    def test_extract_data(self):
        penguins = extract_data()

        self.assertEqual(len(penguins), 344)
        self.assertEqual(penguins[0]["species"], "Adelie")
        self.assertIn("body_mass_g", penguins[0])

    # Test 2: Transform data correctly
    def test_transform_data(self):
        penguins = extract_data()
        summary, rejected = transform_data(penguins)

        self.assertEqual(len(summary), 5)
        self.assertEqual(rejected, 2)
        self.assertEqual(summary[0]["species"], "Adelie")
        self.assertEqual(summary[0]["penguin_count"], 51)
        self.assertEqual(summary[0]["average_body_mass_kg"], 3.71)

    # Test 3: Reject missing and invalid data
    def test_invalid_data(self):
        penguins = [
            {"species": "Adelie", "island": "Torgersen", "body_mass_g": "3750"},
            {"species": "Adelie", "island": "Torgersen", "body_mass_g": "NA"},
            {"species": "Adelie", "island": "Torgersen", "body_mass_g": "invalid"},
            {"species": "Adelie", "island": "Torgersen", "body_mass_g": "0"}
        ]

        summary, rejected = transform_data(penguins)

        self.assertEqual(rejected, 3)
        self.assertEqual(summary[0]["penguin_count"], 1)
        self.assertEqual(summary[0]["average_body_mass_kg"], 3.75)

    # Test 4: Load the summary into an output CSV
    def test_load_data(self):
        penguins = extract_data()
        summary, rejected = transform_data(penguins)

        load_data(summary)

        output_file = Path("output/penguin_summary.csv")
        self.assertTrue(output_file.exists())

        with open(output_file, "r", newline="") as file:
            reader = csv.DictReader(file)
            rows = list(reader)

        self.assertEqual(len(rows), 5)
        self.assertEqual(rows[0]["species"], "Adelie")

    # Test 5: Run the complete pipeline
    def test_complete_pipeline(self):
        run_pipeline()

        output_file = Path("output/penguin_summary.csv")
        self.assertTrue(output_file.exists())

        with open(output_file, "r", newline="") as file:
            reader = csv.DictReader(file)
            rows = list(reader)

        self.assertEqual(len(rows), 5)


if __name__ == "__main__":
    unittest.main()
