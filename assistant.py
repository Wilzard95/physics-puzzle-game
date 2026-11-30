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
    candidates = []
    for speed in range(game.MIN_SPEED, game.MAX_SPEED + 1):
        for angle in range(game.MIN_ANGLE, game.MAX_ANGLE + 1):
            distance = physics.horizontal_range(speed, angle, state["gravity"], level["height"])
            if not physics.target_reached(distance, level["target"], game.TARGET_TOLERANCE):
                continue
            if game.wall_collision_time(speed, angle, state["gravity"], level["height"], level.get("wall")) is not None:
                continue
            cost = abs(angle - state["angle"]) + 5 * abs(speed - state["speed"])
            candidates.append((cost, abs(distance - level["target"]), speed, angle))
    if not candidates:
        return None
    _, _, speed, angle = min(candidates)
    return speed, angle


def get_hint(state):
    """Give a directional hint first; reveal one validated pair after 3 attempts."""
    solution = find_solution(state)
    if solution is None:
        if state["level"] == 3:
            return "No solution at this gravity within the controls. Try changing gravity."
        return "No solution found within the available angle and speed limits."
    speed, angle = solution
    if (speed, angle) == (state["speed"], state["angle"]):
        return "These settings can reach the target. Try launching!"
    if state["attempts"] >= 3:
        return f"One solution: {angle} degrees and {speed} m/s."
    if speed != state["speed"]:
        direction = "increasing" if speed > state["speed"] else "decreasing"
        return f"Try {direction} speed; the angle may also need adjustment."
    direction = "increasing" if angle > state["angle"] else "decreasing"
    return f"Try {direction} the launch angle."
