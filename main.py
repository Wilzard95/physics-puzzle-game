"""Render and control the projectile challenges."""

import pygame
import physics
import game as game_logic
import assistant
from levels import LEVELS

WIDTH, HEIGHT = 1200, 800
GROUND_Y = 645
ORIGIN_X = 100
PIXELS_PER_METER = 12
TARGET_TOLERANCE = game_logic.TARGET_TOLERANCE
BUTTONS = {"angle_minus": pygame.Rect(1010, 245, 35, 30), "angle_plus": pygame.Rect(1100, 245, 35, 30),
           "speed_minus": pygame.Rect(1010, 310, 35, 30), "speed_plus": pygame.Rect(1100, 310, 35, 30),
           "launch": pygame.Rect(850, 452, 135, 42), "reset": pygame.Rect(1000, 452, 135, 42),
           "gravity": pygame.Rect(1015, 365, 120, 32), "hint": pygame.Rect(850, 725, 120, 42),
           "next": pygame.Rect(995, 725, 165, 42)}

BACKGROUND = (15, 24, 43)
PANEL = (26, 39, 61)
TEXT = (235, 242, 250)
MUTED = (157, 177, 198)
TEAL = (94, 220, 205)


def draw_text(screen, font, text, color, x, y):
    screen.blit(font.render(text, True, color), (x, y))


def draw_button(screen, font, rect, label, active=True):
    pygame.draw.rect(screen, (50, 100, 104) if active else (47, 56, 69), rect, border_radius=6)
    surface = font.render(label, True, TEXT if active else MUTED)
    screen.blit(surface, surface.get_rect(center=rect.center))


def draw_scene(screen, fonts, state, elapsed):
    """Draw distances in meters using a separate screen-coordinate scale."""
    title, heading, body, small = fonts
    screen.fill(BACKGROUND)
    draw_text(screen, title, "PHYSICS PUZZLE", TEXT, 42, 25)
    level = LEVELS[state["level"]]
    gravity, height = state["gravity"], level["height"]
    draw_text(screen, small, f"LEVEL {state['level'] + 1:02}  /  {level['name'].upper()}", TEAL, 44, 68)
    draw_text(screen, body, level["tip"], MUTED, 44, 99)
    draw_text(screen, body, f"Attempts: {state['attempts']}", MUTED, 1030, 64)

    # The scene uses a physical origin at ground level; screen y grows downward.
    pygame.draw.rect(screen, (19, 32, 53), (40, 148, 760, 560), border_radius=16)
    pygame.draw.rect(screen, (32, 67, 73), (60, GROUND_Y + 2, 720, 44))
    for distance in range(0, 51, 10):
        x = ORIGIN_X + distance * PIXELS_PER_METER
        pygame.draw.line(screen, (37, 53, 73), (x, 190), (x, GROUND_Y), 1)
        pygame.draw.line(screen, MUTED, (x, GROUND_Y), (x, GROUND_Y + 8), 2)
        draw_text(screen, small, f"{distance} m", MUTED, x - 12, GROUND_Y + 16)
    for grid_height in range(10, 31, 10):
        y = GROUND_Y - grid_height * PIXELS_PER_METER
        pygame.draw.line(screen, (37, 53, 73), (ORIGIN_X, y), (740, y), 1)
        draw_text(screen, small, f"{grid_height} m", MUTED, 50, y - 8)

    pygame.draw.line(screen, (103, 153, 158), (60, GROUND_Y), (780, GROUND_Y), 3)
    target_x = ORIGIN_X + level["target"] * PIXELS_PER_METER
    pygame.draw.line(screen, (255, 195, 111), (target_x - TARGET_TOLERANCE * PIXELS_PER_METER, GROUND_Y), (target_x + TARGET_TOLERANCE * PIXELS_PER_METER, GROUND_Y), 6)
    pygame.draw.line(screen, (255, 195, 111), (target_x, GROUND_Y), (target_x, GROUND_Y - 58), 3)
    pygame.draw.polygon(screen, (255, 195, 111), [(target_x, GROUND_Y - 58), (target_x + 30, GROUND_Y - 48), (target_x, GROUND_Y - 38)])
    draw_text(screen, small, "TARGET", (255, 195, 111), target_x - 20, GROUND_Y - 84)
    if height:
        pygame.draw.rect(screen, (76, 101, 125), (ORIGIN_X - 18, GROUND_Y - height * PIXELS_PER_METER, 36, height * PIXELS_PER_METER))
    draw_text(screen, small, "LAUNCH", TEAL, 72, GROUND_Y - height * PIXELS_PER_METER - 43)
    if "wall" in level:
        left, right, top = level["wall"]
        pygame.draw.rect(screen, (198, 133, 107), (ORIGIN_X + left * PIXELS_PER_METER, GROUND_Y - top * PIXELS_PER_METER, (right - left) * PIXELS_PER_METER, top * PIXELS_PER_METER))

    speed, angle = state["speed"], state["angle"]
    flight = physics.flight_time(speed, angle, gravity, height)
    current_time = min(elapsed, state["stop_time"] if state["state"] in ("Success", "Failed") else flight)
    # Sample the analytical path at fixed time intervals, independent of frame rate.
    points = []
    for index in range(int(current_time / 0.05) + 1):
        x, y = physics.position(speed, angle, gravity, index * 0.05, height)
        points.append((round(ORIGIN_X + x * PIXELS_PER_METER), round(GROUND_Y - 12 - y * PIXELS_PER_METER)))
    x, y = physics.position(speed, angle, gravity, current_time, height)
    projectile = (round(ORIGIN_X + x * PIXELS_PER_METER), round(GROUND_Y - 12 - y * PIXELS_PER_METER))
    points.append(projectile)
    screen.set_clip(pygame.Rect(40, 148, 760, 560))
    if len(points) > 1:
        pygame.draw.lines(screen, (80, 167, 164), False, points, 2)
    pygame.draw.circle(screen, TEAL, projectile, 12)
    screen.set_clip(None)
    if not pygame.Rect(40, 148, 760, 560).collidepoint(projectile):
        draw_text(screen, small, "Projectile outside visible area", MUTED, 490, 210)
    if state["hint"]:
        pygame.draw.rect(screen, (31, 53, 70), (55, 158, 730, 42), border_radius=6)
        draw_text(screen, small, "PHYSICS ASSISTANT: " + state["hint"], TEXT, 65, 170)

    pygame.draw.rect(screen, PANEL, (825, 148, 335, 560), border_radius=16)
    draw_text(screen, heading, "Launch settings", TEXT, 850, 174)
    draw_text(screen, small, "INITIAL CONDITIONS", TEAL, 850, 214)
    draw_text(screen, body, "Angle", MUTED, 850, 251)
    draw_text(screen, small, f"{angle} deg", TEXT, 1049, 253)
    draw_text(screen, body, "Velocity", MUTED, 850, 316)
    draw_text(screen, small, f"{speed} m/s", TEXT, 1049, 318)
    draw_text(screen, small, f"Gravity: {gravity:.2f} m/s2", MUTED, 850, 378)
    if state["level"] == 3:
        planet = {9.81: "Earth", 3.71: "Mars", 1.62: "Moon"}[gravity]
        draw_button(screen, small, BUTTONS["gravity"], f"{planet} / change", state["state"] != "Launching")
    draw_text(screen, body, f"Initial height: {height} m", MUTED, 850, 405)
    editable = state["state"] != "Launching"
    for key in ("angle_minus", "angle_plus", "speed_minus", "speed_plus"):
        draw_button(screen, body, BUTTONS[key], "+" if key.endswith("plus") else "-", editable)
    draw_button(screen, body, BUTTONS["launch"], "Launch", editable)
    draw_button(screen, body, BUTTONS["reset"], "Reset")
    draw_text(screen, heading, "Predicted flight", TEXT, 850, 516)
    distance = physics.horizontal_range(speed, angle, gravity, height)
    draw_text(screen, body, f"Range: {distance:.2f} m", MUTED, 850, 552)
    draw_text(screen, body, f"Max height: {physics.maximum_height(speed, angle, gravity, height):.2f} m", MUTED, 850, 580)
    draw_text(screen, body, f"Flight time: {flight:.2f} s", MUTED, 850, 608)
    result = {"Ready": "Ready to launch", "Launching": "Projectile in flight...", "Success": "Target reached!", "Failed": state["reason"]}[state["state"]]
    draw_text(screen, body, result, TEAL, 850, 662)
    if "wall" in level:
        draw_text(screen, small, "Prediction ignores the wall.", MUTED, 850, 637)
    if state["state"] in ("Success", "Failed"):
        lesson = "Horizontal velocity stays constant without air resistance."
        if state["reason"] == "Hit the wall" and state["state"] == "Failed":
            lesson = "The path must be above the wall across its full width."
        draw_text(screen, small, lesson, MUTED, 44, 715)
    draw_text(screen, small, f"TARGET: {level['target']} m +/- 1 m  |  12 pixels = 1 meter", MUTED, 44, 745)
    draw_button(screen, body, BUTTONS["hint"], "Hint [H]")
    if state["state"] == "Success" and state["level"] < len(LEVELS) - 1:
        draw_button(screen, body, BUTTONS["next"], "Next Level")
    elif state["state"] == "Success":
        draw_text(screen, small, "All levels complete!", TEAL, 1000, 740)


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Physics Puzzle Game")
    fonts = (pygame.font.Font(None, 38), pygame.font.Font(None, 30),
             pygame.font.Font(None, 24), pygame.font.Font(None, 20))
    clock = pygame.time.Clock()
    state = game_logic.new_game()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    state = game_logic.new_game(state["level"])
                elif event.key == pygame.K_SPACE:
                    game_logic.launch(state, pygame.time.get_ticks() / 1000)
                elif event.key == pygame.K_n:
                    state = game_logic.next_level(state)
                elif event.key == pygame.K_g:
                    game_logic.change_gravity(state)
                elif event.key == pygame.K_h:
                    state["hint"] = assistant.get_hint(state)
                elif event.key in (pygame.K_LEFT, pygame.K_RIGHT, pygame.K_DOWN, pygame.K_UP):
                    setting, amount = {pygame.K_LEFT: ("angle", -1), pygame.K_RIGHT: ("angle", 1),
                                       pygame.K_DOWN: ("speed", -1), pygame.K_UP: ("speed", 1)}[event.key]
                    game_logic.adjust(state, setting, amount)
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if BUTTONS["reset"].collidepoint(event.pos):
                    state = game_logic.new_game(state["level"])
                elif BUTTONS["next"].collidepoint(event.pos):
                    state = game_logic.next_level(state)
                elif BUTTONS["gravity"].collidepoint(event.pos):
                    game_logic.change_gravity(state)
                elif BUTTONS["hint"].collidepoint(event.pos):
                    state["hint"] = assistant.get_hint(state)
                elif BUTTONS["launch"].collidepoint(event.pos):
                    game_logic.launch(state, pygame.time.get_ticks() / 1000)
                else:
                    for key, setting, amount in (("angle_minus", "angle", -1), ("angle_plus", "angle", 1), ("speed_minus", "speed", -1), ("speed_plus", "speed", 1)):
                        if BUTTONS[key].collidepoint(event.pos):
                            game_logic.adjust(state, setting, amount)
        now = pygame.time.get_ticks() / 1000
        game_logic.update(state, now)
        elapsed = 0 if state["state"] == "Ready" else now - state["started"]
        draw_scene(screen, fonts, state, elapsed)
        pygame.display.flip()
        clock.tick(60)
    pygame.quit()


if __name__ == "__main__":
    main()
