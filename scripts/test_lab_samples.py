"""Check the report's standalone CSV example and scaffold."""
import csv
import math
import tempfile
import unittest
from pathlib import Path

import new_document


class LabSamplesTest(unittest.TestCase):
    def test_table_and_figure_use_the_copied_samples(self):
        source = new_document.ROOT / "templates" / "lab-report"
        with tempfile.TemporaryDirectory() as tmp:
            destination = Path(tmp) / "lab"
            destination.mkdir()
            new_document.copy_template(source, destination)
            with (destination / "samples.csv").open(newline="", encoding="utf-8") as handle:
                reader = csv.DictReader(handle)
                self.assertEqual(reader.fieldnames, ["time_s", "voltage_V"])
                points = [(float(r["time_s"]), float(r["voltage_V"])) for r in reader]
            self.assertGreaterEqual(len(points), 2)
            for index, (time, voltage) in enumerate(points):
                self.assertTrue(0 <= time <= 0.5 and 0 <= voltage <= 5.4)
                if index:
                    self.assertGreater(time, points[index - 1][0])
            self.assertEqual(
                [round(-5 * math.expm1(-time / 0.1), 2) for time, _ in points],
                [1.97, 3.16, 4.32, 4.91],
            )
            tex = (destination / "main.tex").read_text(encoding="utf-8")
            self.assertEqual(tex.count("{samples.csv}"), 2)
