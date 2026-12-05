"""Tests for the idealized orbital propagation model."""

import math
import unittest

from physics import EARTH_RADIUS_KM, SPEED_OF_LIGHT_KM_S, calculate_delay, compare_orbits


class DelayTests(unittest.TestCase):
    def test_geo_at_zenith(self):
        result = calculate_delay(35786, 90)
        self.assertAlmostEqual(result.round_trip_ms, 4 * 35786 / SPEED_OF_LIGHT_KM_S * 1000, places=8)
        self.assertAlmostEqual(result.round_trip_ms, 477.48, delta=0.05)

    def test_polar_at_zenith(self):
        self.assertAlmostEqual(calculate_delay(850, 90).round_trip_ms, 11.34, delta=0.05)

    def test_commercial_at_zenith(self):
        self.assertAlmostEqual(calculate_delay(550, 90).round_trip_ms, 7.34, delta=0.05)

    def test_slant_distance_matches_altitude_at_zenith(self):
        self.assertAlmostEqual(calculate_delay(1200, 90).slant_distance_km, 1200, places=6)

    def test_slant_distance_increases_at_low_elevation(self):
        self.assertGreater(calculate_delay(550, 20).round_trip_ms,
                           calculate_delay(550, 90).round_trip_ms)

    def test_horizon_distance(self):
        altitude = 850
        expected = math.sqrt((EARTH_RADIUS_KM + altitude) ** 2 - EARTH_RADIUS_KM ** 2)
        self.assertAlmostEqual(calculate_delay(altitude, 0).slant_distance_km, expected, places=6)

    def test_rtt_is_double_one_way(self):
        result = calculate_delay(35786, 45)
        self.assertAlmostEqual(result.round_trip_ms, 2 * result.one_way_ms, places=10)

    def test_default_comparison(self):
        self.assertEqual(len(compare_orbits()), 3)
        self.assertEqual(len(compare_orbits(60, 1200)), 4)

    def test_invalid_altitudes(self):
        for altitude in (-1, 0, 100001, math.nan, math.inf):
            with self.subTest(altitude=altitude), self.assertRaises(ValueError):
                calculate_delay(altitude)

    def test_invalid_elevation(self):
        for elevation in (-1, 91, math.nan, math.inf):
            with self.subTest(elevation=elevation), self.assertRaises(ValueError):
                calculate_delay(550, elevation)


if __name__ == "__main__":
    unittest.main()
