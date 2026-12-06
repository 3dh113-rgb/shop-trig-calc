#!/usr/bin/env python3
"""Tests for shop_trig_calc."""

from __future__ import annotations

import math
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from shop_trig_calc import (
    bolt_circle,
    cartesian_to_polar,
    main,
    polar_to_cartesian,
    solve_right_triangle,
)


class TestTriangle(unittest.TestCase):
    def test_3_4_5(self):
        r = solve_right_triangle(a=3.0, b=4.0)
        self.assertAlmostEqual(r["c"], 5.0)
        self.assertAlmostEqual(r["angle_a_deg"], math.degrees(math.atan2(3, 4)))
        self.assertAlmostEqual(r["angle_c_deg"], 90.0)

    def test_from_hyp_and_angle(self):
        r = solve_right_triangle(c=10.0, angle_a_deg=30.0)
        self.assertAlmostEqual(r["a"], 5.0)
        self.assertAlmostEqual(r["b"], 5.0 * math.sqrt(3.0))
        self.assertAlmostEqual(r["angle_b_deg"], 60.0)

    def test_bad_inputs(self):
        with self.assertRaises(ValueError):
            solve_right_triangle(a=5.0, c=3.0)
        with self.assertRaises(ValueError):
            solve_right_triangle(a=1.0)


class TestPolar(unittest.TestCase):
    def test_roundtrip(self):
        x, y = polar_to_cartesian(5.0, 36.8698976458)  # approx 3-4-5
        r, ang = cartesian_to_polar(x, y)
        self.assertAlmostEqual(r, 5.0, places=5)

    def test_axis(self):
        x, y = polar_to_cartesian(2.0, 0.0)
        self.assertAlmostEqual(x, 2.0)
        self.assertAlmostEqual(y, 0.0)
        x, y = polar_to_cartesian(2.0, 90.0)
        self.assertAlmostEqual(x, 0.0, places=10)
        self.assertAlmostEqual(y, 2.0)


class TestBoltCircle(unittest.TestCase):
    def test_four_holes_cardinal(self):
        holes = bolt_circle(pcd=100.0, holes=4, start_angle_deg=0.0)
        self.assertEqual(len(holes), 4)
        # hole 1 at (50, 0)
        self.assertAlmostEqual(holes[0][2], 50.0)
        self.assertAlmostEqual(holes[0][3], 0.0, places=10)
        # hole 2 at 90 deg -> (0, 50)
        self.assertAlmostEqual(holes[1][2], 0.0, places=10)
        self.assertAlmostEqual(holes[1][3], 50.0)

    def test_bad(self):
        with self.assertRaises(ValueError):
            bolt_circle(pcd=0, holes=4)


class TestCLI(unittest.TestCase):
    def test_triangle_cli(self):
        self.assertEqual(main(["triangle", "--a", "3", "--b", "4"]), 0)

    def test_bolt_cli(self):
        self.assertEqual(
            main(["bolt-circle", "--pcd", "100", "--holes", "6", "--start-angle", "0"]),
            0,
        )

    def test_polar_cli(self):
        self.assertEqual(main(["polar", "--r", "10", "--angle", "45"]), 0)


if __name__ == "__main__":
    unittest.main()
