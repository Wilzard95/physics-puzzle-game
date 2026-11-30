import unittest
from unittest.mock import patch

import assistant
import game
import physics
from levels import LEVELS


class AssistantTests(unittest.TestCase):
    def test_solutions_obey_game_rules(self):
        for index, level in enumerate(LEVELS):
            gravities = (9.81, 3.71, 1.62) if index == 3 else (level["gravity"],)
            for gravity in gravities:
                with self.subTest(level=index, gravity=gravity):
                    state = game.new_game(index)
                    state["gravity"] = gravity
                    solution = assistant.find_solution(state)
                    self.assertIsNotNone(solution)
                    speed, angle = solution
                    self.assertTrue(game.MIN_SPEED <= speed <= game.MAX_SPEED)
                    self.assertTrue(game.MIN_ANGLE <= angle <= game.MAX_ANGLE)
                    distance = physics.horizontal_range(speed, angle, gravity, level["height"])
                    self.assertTrue(physics.target_reached(distance, level["target"], game.TARGET_TOLERANCE))
                    self.assertIsNone(game.wall_collision_time(speed, angle, gravity, level["height"], level.get("wall")))
                    state["speed"], state["angle"] = solution
                    game.launch(state, 0)
                    game.update(state, 100)
                    self.assertEqual(state["state"], "Success")

    def test_hint_reveals_numbers_only_after_three_attempts(self):
        state = game.new_game()
        self.assertNotIn("One solution:", assistant.get_hint(state))
        state["attempts"] = 3
        self.assertIn("One solution:", assistant.get_hint(state))

    def test_current_valid_settings_and_impossible_target(self):
        state = game.new_game()
        state["speed"] = 22
        self.assertIn("can reach", assistant.get_hint(state))
        impossible = dict(LEVELS[0], target=10000)
        with patch.object(assistant, "LEVELS", [impossible]):
            self.assertIsNone(assistant.find_solution(state))
            self.assertIn("No solution", assistant.get_hint(state))
