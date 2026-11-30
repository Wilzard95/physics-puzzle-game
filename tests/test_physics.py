import math
import unittest

import physics


class ProjectileTests(unittest.TestCase):
    def test_known_example(self):
        vx, vy = physics.velocity_components(20, 45)
        self.assertAlmostEqual(vx, 14.142, places=3)
        self.assertAlmostEqual(vy, 14.142, places=3)
        self.assertAlmostEqual(physics.flight_time(20, 45, 9.81), 2.883, places=3)
        self.assertAlmostEqual(physics.maximum_height(20, 45, 9.81), 10.194, places=3)
        self.assertAlmostEqual(physics.horizontal_range(20, 45, 9.81), 40.775, places=3)

    def test_horizontal_launch_from_height(self):
        t = physics.flight_time(10, 0, 9.81, 20)
        self.assertAlmostEqual(t, math.sqrt(40 / 9.81))
        self.assertAlmostEqual(physics.position(10, 0, 9.81, t, 20)[1], 0)
        self.assertAlmostEqual(physics.velocity(10, 0, 9.81, t)[1], -9.81 * t)

    def test_landing_at_nonzero_height(self):
        t = physics.flight_time(10, 30, 9.81, 20, 5)
        x, y = physics.position(10, 30, 9.81, t, 20)
        self.assertAlmostEqual(y, 5)
        self.assertAlmostEqual(x, physics.horizontal_range(10, 30, 9.81, 20, 5))

    def test_angles_zero_speed_and_gravity(self):
        self.assertGreater(physics.horizontal_range(20, 5, 9.81), 0)
        self.assertLess(physics.horizontal_range(20, 85, 9.81), physics.horizontal_range(20, 45, 9.81))
        self.assertEqual(physics.flight_time(0, 45, 9.81), 0)
        self.assertGreater(physics.flight_time(20, 45, 1.62), physics.flight_time(20, 45, 9.81))

    def test_invalid_inputs(self):
        for args in [(-1, 45, 9.81), (20, 91, 9.81), (20, 45, 0), (math.nan, 45, 9.81)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                physics.flight_time(*args)

    def test_target_boundaries(self):
        self.assertTrue(physics.target_reached(49, 50, 1))
        self.assertFalse(physics.target_reached(48.99, 50, 1))


if __name__ == "__main__":
    unittest.main()
