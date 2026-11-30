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
        self.assertEqual(state["state"], "Failed")

    def test_success_adjustment_and_limits(self):
        state = game.new_game()
        game.adjust(state, "speed", 2)
        game.launch(state, 0)
        game.update(state, 10)
        self.assertEqual(state["state"], "Success")
        game.adjust(state, "angle", 100)
        self.assertEqual((state["state"], state["angle"]), ("Ready", 90))
        self.assertEqual(game.new_game()["attempts"], 0)

    def test_wall_collision_and_clearance(self):
        wall = (23, 25, 8)
        self.assertIsNotNone(game.wall_collision_time(23, 20, 9.81, 0, wall))
        self.assertIsNone(game.wall_collision_time(22, 45, 9.81, 0, wall))
        state = game.new_game(2)
        state["angle"] = 20
        state["speed"] = 23
        game.launch(state, 0)
        game.update(state, 10)
        self.assertEqual((state["state"], state["reason"]), ("Failed", "Hit the wall"))

    def test_progression_and_gravity(self):
        state = game.new_game()
        self.assertEqual(game.next_level(state)["level"], 0)
        state["state"] = "Success"
        self.assertEqual(game.next_level(state)["level"], 1)
        state = game.new_game(3)
        game.change_gravity(state)
        self.assertEqual(state["gravity"], 3.71)
        game.launch(state, 0)
        game.change_gravity(state)
        self.assertEqual(state["gravity"], 3.71)

    def test_collision_with_wall_top_between_frames(self):
        t = game.wall_collision_time(18, 50, 9.81, 0, (23, 25, 8))
        x, y = physics.position(18, 50, 9.81, t)
        self.assertGreater(x, 23)
        self.assertLess(x, 25)
        self.assertAlmostEqual(y, 8)

    def test_all_levels_can_be_completed(self):
        solutions = [(22, 45), (23, 36), (22, 45), (22, 45), (21, 45)]
        for index, (speed, angle) in enumerate(solutions):
            with self.subTest(level=LEVELS[index]["name"]):
                state = game.new_game(index)
                state["speed"], state["angle"] = speed, angle
                game.launch(state, 0)
                game.update(state, 100)
                self.assertEqual(state["state"], "Success")
