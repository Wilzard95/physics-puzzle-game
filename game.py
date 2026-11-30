"""Simple state transitions and obstacle detection for the levels."""

import math
import physics
from levels import LEVELS

GRAVITY = 9.81
TARGET_TOLERANCE = 1
OBJECT_VISUAL_LIFT = 1.0
MIN_SPEED, MAX_SPEED = 5, 23
MIN_ANGLE, MAX_ANGLE = 0, 90


def new_game(level_index=0):
    return {"angle": 45, "speed": 20, "gravity": LEVELS[level_index]["gravity"], "level": level_index,
            "attempts": 0, "state": "Ready", "started": 0.0, "stop_time": 0.0, "reason": "", "hint": "",
            "world_time": 0.0, "launch_x": 0.0, "launch_height": LEVELS[level_index]["height"],
            "shot_result": None, "impact_target": None, "hint_index": 0}


def launcher_position(level, now):
    motion = level.get("launcher_motion")
    if not motion:
        return 0.0
    amplitude, period = motion
    return amplitude * (1 + math.sin(2 * math.pi * now / period)) / 2


def target_position(level, now):
    motion = level.get("target_motion")
    if not motion:
        return level["target"]
    amplitude, period = motion
    return level["target"] + amplitude * math.sin(2 * math.pi * now / period)


def launcher_height(level, now):
    motion = level.get("launcher_vertical")
    return level["height"] + (motion[0] * math.sin(2 * math.pi * now / motion[1]) if motion else 0)


def target_height(level, now):
    motion = level.get("target_vertical")
    return level.get("target_height", 0) + (motion[0] * math.sin(2 * math.pi * now / motion[1]) if motion else 0)


def intercept_time(level, speed, angle, gravity, launch_x, height, now, flight):
    """Find a horizontal crossing where the height differs by at most one meter."""
    vx, vy = physics.velocity_components(speed, angle)
    motion = level.get("target_motion", (0, 1))
    if launch_x + vx * flight < level["target"] - motion[0]:
        return None

    def separation(t):
        return launch_x + vx * t - target_position(level, now + t)

    previous_t = 0.0
    previous = separation(0)
    steps = max(1, math.ceil(flight / 0.05))
    for index in range(1, steps + 1):
        t = flight * index / steps
        value = separation(t)
        if previous <= 0 <= value:
            low, high = previous_t, t
            for _ in range(32):
                mid = (low + high) / 2
                if separation(mid) < 0:
                    low = mid
                else:
                    high = mid
            hit_time = (low + high) / 2
            y = height + vy * hit_time - gravity * hit_time ** 2 / 2
            if abs(y - target_height(level, now + hit_time)) <= TARGET_TOLERANCE:
                return hit_time
        previous_t, previous = t, value
    return None


def evaluate_shot(level, speed, angle, gravity, now, launch_x, height):
    """Calculate a result using the same rules for the game and assistant."""
    flight = physics.flight_time(speed, angle, gravity, height)
    wall = wall_collision_time(speed, angle, gravity, height, level.get("wall"))
    if "target_vertical" in level:
        hit_time = intercept_time(level, speed, angle, gravity, launch_x, height, now, flight)
        if hit_time is not None and (wall is None or hit_time < wall):
            return {"time": hit_time, "hit": True, "reason": "", "target": target_position(level, now + hit_time)}
    stop = wall if wall is not None else flight
    distance = launch_x + physics.velocity_components(speed, angle)[0] * stop
    target = target_position(level, now + stop)
    hit = "target_vertical" not in level and wall is None and physics.target_reached(distance, target, TARGET_TOLERANCE)
    if wall is not None:
        reason = "Hit the fence"
    elif "target_vertical" in level:
        reason = "Missed the moving target"
    else:
        reason = "Landed short" if distance < target else "Overshot target"
    return {"time": stop, "hit": hit, "reason": reason, "target": target}


def adjust(game, setting, amount):
    if game["state"] == "Launching":
        return
    limits = {"angle": (MIN_ANGLE, MAX_ANGLE), "speed": (MIN_SPEED, MAX_SPEED)}
    low, high = limits[setting]
    game[setting] = max(low, min(high, game[setting] + amount))
    game["state"] = "Ready"
    game["hint"] = ""
    game["impact_target"] = None


def change_gravity(game):
    if game["level"] == 3 and game["state"] != "Launching":
        values = [3.71, 1.62]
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
    game["world_time"] = now
    game["launch_x"] = launcher_position(LEVELS[game["level"]], now)
    game["launch_height"] = launcher_height(LEVELS[game["level"]], now)
    game["shot_result"] = evaluate_shot(LEVELS[game["level"]], game["speed"], game["angle"], game["gravity"], now, game["launch_x"], game["launch_height"])
    game["impact_target"] = None
    game["state"] = "Launching"
    game["hint"] = ""


def update(game, now):
    game["world_time"] = now
    if game["state"] != "Launching":
        return
    result = game["shot_result"]
    if now - game["started"] >= result["time"]:
        game["stop_time"] = result["time"]
        game["impact_target"] = result["target"]
        game["state"] = "Success" if result["hit"] else "Failed"
        game["reason"] = result["reason"]
