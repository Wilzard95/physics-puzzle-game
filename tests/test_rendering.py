"""Check that the displayed projectile uses the level's physical height."""

import os
import unittest

os.environ["SDL_VIDEODRIVER"] = "dummy"
os.environ["SDL_AUDIODRIVER"] = "dummy"

import pygame
import game
import main
import physics
from levels import LEVELS


class RenderingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        pygame.init()
        cls.screen = pygame.display.set_mode((main.WIDTH, main.HEIGHT))
        cls.fonts = tuple(pygame.font.Font(None, size) for size in (38, 30, 24, 20))

    @classmethod
    def tearDownClass(cls):
        pygame.quit()

    def test_projectile_starts_and_lands_at_expected_heights(self):
        for level_index in (0, 4):
            with self.subTest(level=level_index):
                state = game.new_game(level_index)
                level_height = LEVELS[level_index]["height"]
                main.draw_scene(self.screen, self.fonts, state, 0)
                start_y = main.GROUND_Y - 12 - level_height * main.PIXELS_PER_METER
                self.assertEqual(self.screen.get_at((main.ORIGIN_X, start_y))[:3], main.TEAL)

                game.launch(state, 0)
                game.update(state, 100)
                main.draw_scene(self.screen, self.fonts, state, 100)
                distance = physics.horizontal_range(state["speed"], state["angle"], state["gravity"], level_height)
                landing_x = round(main.ORIGIN_X + distance * main.PIXELS_PER_METER)
                self.assertEqual(self.screen.get_at((landing_x, main.GROUND_Y - 12))[:3], main.TEAL)
