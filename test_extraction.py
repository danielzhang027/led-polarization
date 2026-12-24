"""Run with python3 -m unittest -v from the repository root."""

import csv
import io
import unittest

from extraction import INTERFACES, Interface, write_sweep


class TestExtraction(unittest.TestCase):
    def test_equal_source_matches_hand_calculation(self):
        # For a 50/50 source, divide each efficiency by two before adding.
        for lens, total, tm_percent in zip(
            INTERFACES, (0.02225, 0.04275, 0.05605), (11.0, 15.8, 17.6), strict=True
        ):
            with self.subTest(interface=lens.name):
                efficiency, share = lens.output(0.5)
                self.assertAlmostEqual(efficiency, total)
                self.assertEqual(round(share * 100, 1), tm_percent)

    def test_pure_sources(self):
        for lens in INTERFACES:
            self.assertEqual(lens.output(0), (lens.te, 0))
            self.assertEqual(lens.output(1), (lens.tm, 1))

    def test_identical_efficiencies_preserve_mix(self):
        lens = Interface("Symmetric", 0.31, 0.31)
        total, share = lens.output(0.73)
        self.assertAlmostEqual(total, 0.31)
        self.assertAlmostEqual(share, 0.73)

    def test_parity_is_a_fifty_fifty_output(self):
        for lens in INTERFACES:
            self.assertAlmostEqual(lens.output(lens.parity)[1], 0.5)

    def test_invalid_inputs(self):
        for bad in [-1, 1.01, float("inf"), float("nan")]:
            with self.assertRaises(ValueError):
                INTERFACES[0].output(bad)
            with self.assertRaises(ValueError):
                Interface("Invalid", bad, 0.5)
        with self.assertRaises(ValueError):
            Interface("Unextractable", 0.1, 0)

    def test_sweep_coverage_and_order(self):
        stream = io.StringIO()
        write_sweep(stream)
        rows = list(csv.DictReader(io.StringIO(stream.getvalue())))
        self.assertEqual(len(rows), 303)
        for lens in INTERFACES:
            samples = [row for row in rows if row["interface"] == lens.name]
            self.assertEqual([float(row["source_tm"]) for row in samples],
                             [i / 100 for i in range(101)])
            shares = [float(row["output_tm"]) for row in samples]
            self.assertEqual((shares[0], shares[-1]), (0, 1))
            self.assertTrue(all(a < b for a, b in zip(shares, shares[1:])))


if __name__ == "__main__":
    unittest.main()
