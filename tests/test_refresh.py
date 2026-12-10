import csv
import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
class RefreshContract(unittest.TestCase):
    def test_complete_years_and_centered_mean(self):
        annual = list(csv.DictReader((ROOT/'data/global-temp-annual.csv').read_text().splitlines()))
        smooth = list(csv.DictReader((ROOT/'data/global-temp-5yr.csv').read_text().splitlines()))
        self.assertGreaterEqual(int(annual[-1]['Year']), 2025)
        self.assertGreaterEqual(len(annual), 146)
        mirror = json.loads((ROOT/'data/global-temp-annual.json').read_text())
        self.assertEqual(len(mirror), len(annual))
        for a, b in zip(annual, mirror):
            self.assertEqual(a['Year'], b['Year'])
            for k in list(a)[1:]: self.assertEqual(float(a[k]), b[k])
        self.assertEqual([r['Year'] for r in annual], [r['Year'] for r in smooth])
        self.assertEqual(next(r for r in annual if r['Year'] == '2024')['Land and Ocean'], '1.28')
        for i, row in enumerate(smooth):
            for field in list(row)[1:]:
                if i < 2 or i >= len(annual)-2:
                    self.assertEqual(row[field], '')
                else:
                    expected = sum(float(r[field]) for r in annual[i-2:i+3])/5
                    self.assertAlmostEqual(float(row[field]), expected, delta=.00501)
if __name__ == '__main__': unittest.main()
