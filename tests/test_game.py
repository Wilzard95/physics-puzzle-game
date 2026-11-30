import unittest

import game
import physics
from levels import LEVELS


class GameTests(unittest.TestCase):
    def test_launch_and_prevent_simultaneous_attempts(self):
        state = game.new_game()
        game.launch(state, 10)
        game.launch(state, 11)
        game.adjust(state, "angle", 1)
        self.assertEqual((state["attempts"], state["angle"], state["state"]), (1, 45, "Launching"))
        game.update(state, 14)
        self.assertIn(state["state"], ("Success", "Failed"))

    def test_success_adjustment_and_limits(self):
        import assistant
        state = game.new_game()
        state["speed"], state["angle"] = assistant.find_solution(state)
        game.launch(state, 0)
        game.update(state, 10)
        self.assertEqual(state["state"], "Success")
        game.adjust(state, "angle", 100)
        self.assertEqual((state["state"], state["angle"]), ("Ready", 90))
        self.assertEqual(game.new_game()["attempts"], 0)

    def test_wall_collision_and_clearance(self):
        wall = (23, 25, 6)
        self.assertIsNotNone(game.wall_collision_time(23, 20, 9.81, 0, wall))
        self.assertIsNone(game.wall_collision_time(22, 45, 9.81, 0, wall))
        state = game.new_game(2)
        state["angle"] = 20
        state["speed"] = 23
        game.launch(state, 0)
        game.update(state, 10)
        self.assertEqual((state["state"], state["reason"]), ("Failed", "Hit the fence"))

    def test_progression_and_gravity(self):
        state = game.new_game()
        self.assertEqual(game.next_level(state)["level"], 0)
        state["state"] = "Success"
        self.assertEqual(game.next_level(state)["level"], 1)
        state = game.new_game(3)
        self.assertEqual(state["gravity"], 3.71)
        game.change_gravity(state)
        self.assertEqual(state["gravity"], 1.62)
        game.launch(state, 0)
        game.change_gravity(state)
        self.assertEqual(state["gravity"], 1.62)

    def test_collision_with_wall_top_between_frames(self):
        t = game.wall_collision_time(18, 50, 9.81, 0, (23, 25, 8))
        x, y = physics.position(18, 50, 9.81, t)
        self.assertGreater(x, 23)
        self.assertLess(x, 25)
        self.assertAlmostEqual(y, 8)

    def test_all_levels_can_be_completed(self):
        import assistant
        for index in range(len(LEVELS)):
            with self.subTest(level=LEVELS[index]["name"]):
                state = game.new_game(index)
                state["speed"], state["angle"] = assistant.find_solution(state)
                game.launch(state, 0)
                game.update(state, 100)
                self.assertEqual(state["state"], "Success")

    def test_moving_target_uses_impact_time_even_with_delayed_update(self):
        import assistant
        state = game.new_game(5)
        game.update(state, 2.0)
        state["speed"], state["angle"] = assistant.find_solution(state)
        game.launch(state, 2.0)
        flight = physics.flight_time(state["speed"], state["angle"], state["gravity"], LEVELS[5]["height"])
        game.update(state, 100)
        self.assertEqual(state["state"], "Success")
        self.assertAlmostEqual(state["impact_target"], game.target_position(LEVELS[5], 2.0 + flight))
        self.assertNotEqual(game.target_position(LEVELS[5], 2.0), state["impact_target"])

    def test_launcher_position_is_captured_when_released(self):
        state = game.new_game(4)
        game.launch(state, 2)
        released = state["launch_x"]
        game.update(state, 3)
        self.assertEqual(state["launch_x"], released)
        self.assertNotEqual(released, game.launcher_position(LEVELS[4], 3))

    def test_vertical_platform_height_is_captured_on_release(self):
        state = game.new_game(6)
        game.launch(state, 1)
        released_height = state["launch_height"]
        self.assertAlmostEqual(released_height, game.launcher_height(LEVELS[6], 1))
        game.update(state, 2)
        self.assertEqual(state["launch_height"], released_height)
        self.assertNotAlmostEqual(released_height, game.launcher_height(LEVELS[6], 2.5))

    def test_airborne_hit_stops_before_landing_independent_of_update_delay(self):
        import assistant
        state = game.new_game(9)
        game.update(state, 3.5)
        state["speed"], state["angle"] = assistant.find_solution(state)
        game.launch(state, 3.5)
        game.update(state, 100)
        self.assertEqual(state["state"], "Success")
        flight = physics.flight_time(state["speed"], state["angle"], state["gravity"], state["launch_height"])
        self.assertLess(state["stop_time"], flight)
        x, y = physics.position(state["speed"], state["angle"], state["gravity"], state["stop_time"], state["launch_height"])
        target_time = state["started"] + state["stop_time"]
        self.assertAlmostEqual(state["launch_x"] + x, game.target_position(LEVELS[9], target_time), places=6)
        self.assertLessEqual(abs(y - game.target_height(LEVELS[9], target_time)), game.TARGET_TOLERANCE)

    def test_airborne_hit_requires_close_height_at_horizontal_crossing(self):
        speed, angle, gravity = 20, 30, 9.81
        flight = physics.flight_time(speed, angle, gravity)
        x, y = physics.position(speed, angle, gravity, 1.0)
        level = {"target": x, "target_height": y - 0.99, "target_vertical": (0, 8)}
        self.assertIsNotNone(game.intercept_time(level, speed, angle, gravity, 0, 0, 0, flight))
        level["target_height"] = y - 1.01
        self.assertIsNone(game.intercept_time(level, speed, angle, gravity, 0, 0, 0, flight))
