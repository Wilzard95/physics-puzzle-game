"""Simple state transitions and obstacle detection for the levels."""

import physics
from levels import LEVELS

GRAVITY = 9.81
TARGET_TOLERANCE = 1
MIN_SPEED, MAX_SPEED = 5, 23
MIN_ANGLE, MAX_ANGLE = 0, 90


def new_game(level_index=0):
    return {"angle": 45, "speed": 20, "gravity": LEVELS[level_index]["gravity"], "level": level_index,
            "attempts": 0, "state": "Ready", "started": 0.0, "stop_time": 0.0, "reason": "", "hint": ""}


def adjust(game, setting, amount):
    if game["state"] == "Launching":
        return
    limits = {"angle": (MIN_ANGLE, MAX_ANGLE), "speed": (MIN_SPEED, MAX_SPEED)}
    low, high = limits[setting]
    game[setting] = max(low, min(high, game[setting] + amount))
    game["state"] = "Ready"
    game["hint"] = ""


def change_gravity(game):
    if game["level"] == 3 and game["state"] != "Launching":
        values = [9.81, 3.71, 1.62]
        game["gravity"] = values[(values.index(game["gravity"]) + 1) % len(values)]
        game["state"] = "Ready"
        game["hint"] = ""


def next_level(game):
    if game["state"] == "Success" and game["level"] < len(LEVELS) - 1:
        return new_game(game["level"] + 1)
    return game


def wall_collision_time(speed, angle, gravity, height, wall):
    """Return first point-mass intersection with a vertical rectangular wall."""
    if wall is None:
        return None
    vx, _ = physics.velocity_components(speed, angle)
    if vx < 1e-9:
        return None
    left, right, top = wall
    entry, exit_time = left / vx, right / vx
    landing = physics.flight_time(speed, angle, gravity, height)
    if entry > landing:
        return None
    exit_time = min(exit_time, landing)
    entry_y = physics.position(speed, angle, gravity, entry, height)[1]
    if entry_y <= top:
        return entry
    exit_y = physics.position(speed, angle, gravity, exit_time, height)[1]
    if exit_y > top:
        return None
    # Descending crossing of the wall top, found without frame-dependent sampling.
    low, high = entry, exit_time
    for _ in range(50):
        mid = (low + high) / 2
        if physics.position(speed, angle, gravity, mid, height)[1] > top:
            low = mid
        else:
            high = mid
    return high


def launch(game, now):
    if game["state"] == "Launching":
        return
    game["attempts"] += 1
    game["started"] = now
    game["state"] = "Launching"
    game["hint"] = ""


def update(game, now):
    if game["state"] != "Launching":
        return
    level = LEVELS[game["level"]]
    flight = physics.flight_time(game["speed"], game["angle"], game["gravity"], level["height"])
    collision = wall_collision_time(game["speed"], game["angle"], game["gravity"], level["height"], level.get("wall"))
    stop = collision if collision is not None else flight
    if now - game["started"] >= stop:
        game["stop_time"] = stop
        distance = physics.horizontal_range(game["speed"], game["angle"], game["gravity"], level["height"])
        hit = collision is None and physics.target_reached(distance, level["target"], TARGET_TOLERANCE)
        game["state"] = "Success" if hit else "Failed"
        game["reason"] = "Hit the wall" if collision is not None else ("Landed short" if distance < level["target"] else "Overshot target")
