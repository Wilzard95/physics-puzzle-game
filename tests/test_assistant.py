import unittest
from unittest.mock import patch

import assistant
import game
import physics
from levels import LEVELS


class AssistantTests(unittest.TestCase):
    def test_solutions_obey_game_rules(self):
        for index, level in enumerate(LEVELS):
            gravities = (3.71, 1.62) if index == 3 else (level["gravity"],)
            for gravity in gravities:
                with self.subTest(level=index, gravity=gravity):
                    state = game.new_game(index)
                    state["gravity"] = gravity
                    solution = assistant.find_solution(state)
                    self.assertIsNotNone(solution)
                    speed, angle = solution
                    self.assertTrue(game.MIN_SPEED <= speed <= game.MAX_SPEED)
                    self.assertTrue(game.MIN_ANGLE <= angle <= game.MAX_ANGLE)
                    state["speed"], state["angle"] = solution
                    game.launch(state, 0)
                    game.update(state, 100)
                    self.assertEqual(state["state"], "Success")
                    if "target_vertical" in level:
                        x, y = physics.position(speed, angle, gravity, state["stop_time"], state["launch_height"])
                        self.assertAlmostEqual(state["launch_x"] + x, game.target_position(level, state["stop_time"]), places=6)
                        self.assertLessEqual(abs(y - game.target_height(level, state["stop_time"])), game.TARGET_TOLERANCE)

    def test_hints_are_conceptual_even_after_many_attempts(self):
        for index in range(len(LEVELS)):
            state = game.new_game(index)
            state["attempts"] = 20
            hints = [assistant.get_hint(state) for _ in range(12)]
            self.assertGreater(len(set(hints)), 1)
            for hint in hints:
                self.assertFalse(any(character.isdigit() for character in hint))
                self.assertNotIn("solution", hint.lower())

    def test_current_valid_settings_and_impossible_target(self):
        state = game.new_game()
        state["speed"], state["angle"] = assistant.find_solution(state)
        self.assertNotIn("can reach", assistant.get_hint(state))
        impossible = dict(LEVELS[0], target=10000)
        with patch.object(assistant, "LEVELS", [impossible]):
            self.assertIsNone(assistant.find_solution(state))
            self.assertNotIn("solution", assistant.get_hint(state).lower())

    def test_moving_scenarios_at_multiple_times(self):
        for index in (4, 5, 6, 7, 8, 9):
            for now in (0, 1.5, 3.5, 6.0):
                with self.subTest(level=index, now=now):
                    state = game.new_game(index)
                    game.update(state, now)
                    state["speed"], state["angle"] = assistant.find_solution(state)
                    game.launch(state, now)
                    game.update(state, now + 100)
                    self.assertEqual(state["state"], "Success")
