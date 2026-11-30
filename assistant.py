"""Find feasible integer launch settings using the game's physical rules."""

import game
import physics
from levels import LEVELS


def find_solution(state):
    """Choose a valid pair close to current settings, or None if none exists.

    One m/s of speed change is weighted like five degrees of angle change.
    Ties prefer smaller landing error, then lower speed and angle.
    """
    level = LEVELS[state["level"]]
    now = state["world_time"]
    launch_x = game.launcher_position(level, now)
    height = game.launcher_height(level, now)
    candidates = []
    for speed in range(game.MIN_SPEED, game.MAX_SPEED + 1):
        for angle in range(game.MIN_ANGLE, game.MAX_ANGLE + 1):
            result = game.evaluate_shot(level, speed, angle, state["gravity"], now, launch_x, height)
            if not result["hit"]:
                continue
            cost = abs(angle - state["angle"]) + 5 * abs(speed - state["speed"])
            x, y = physics.position(speed, angle, state["gravity"], result["time"], height)
            error = abs(y + game.OBJECT_VISUAL_LIFT - game.target_height(level, now + result["time"])) if "target_vertical" in level else abs(launch_x + x - result["target"])
            candidates.append((cost, error, speed, angle))
    if not candidates:
        return None
    _, _, speed, angle = min(candidates)
    return speed, angle


def get_hint(state):
    """Cycle through conceptual explanations without revealing launch settings."""
    level = LEVELS[state["level"]]
    tips = ["Without air resistance, horizontal velocity stays constant.",
            "Gravity reduces upward velocity and then pulls the object down.",
            "Angle changes how velocity is divided between up and forward.",
            "At the same angle, greater speed generally increases range."]
    if "wall" in level:
        tips.append("An obstacle requires enough height throughout its width.")
    if state["level"] == 3:
        tips.append("Lower gravity gives an object more time in the air.")
    if "launcher_motion" in level or "launcher_vertical" in level:
        tips.append("A moving launch point changes position as you wait.")
    if "launcher_vertical" in level or level["height"] > 0:
        tips.append("A higher launch point can increase the time before landing.")
    if "target_motion" in level or "target_vertical" in level:
        tips.append("A moving target changes position while the object is in flight.")
    if "target_vertical" in level:
        tips.append("For a moving target, position and timing both matter.")
    tip = tips[state["hint_index"] % len(tips)]
    state["hint_index"] += 1
    return tip
