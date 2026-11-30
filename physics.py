"""Analytical projectile motion in SI units, without air resistance."""

import math


def velocity_components(speed, angle):
    if not math.isfinite(speed) or speed < 0 or not math.isfinite(angle) or not 0 <= angle <= 90:
        raise ValueError("Speed must be nonnegative and angle must be between 0 and 90 degrees")
    radians = math.radians(angle)
    return speed * math.cos(radians), speed * math.sin(radians)


def position(speed, angle, gravity, time, initial_height=0):
    vx, vy = velocity_components(speed, angle)
    if not math.isfinite(gravity) or gravity <= 0 or not math.isfinite(time) or time < 0 or not math.isfinite(initial_height) or initial_height < 0:
        raise ValueError("Gravity must be positive; time and height must be nonnegative")
    return vx * time, initial_height + vy * time - gravity * time ** 2 / 2


def velocity(speed, angle, gravity, time):
    position(speed, angle, gravity, time)  # validate inputs
    vx, vy = velocity_components(speed, angle)
    return vx, vy - gravity * time


def flight_time(speed, angle, gravity, initial_height=0, landing_height=0):
    _, vy = velocity_components(speed, angle)
    if (not math.isfinite(gravity) or gravity <= 0 or not math.isfinite(initial_height)
            or not math.isfinite(landing_height) or initial_height < landing_height or landing_height < 0):
        raise ValueError("Gravity must be positive and initial height must be at least landing height")
    return (vy + math.sqrt(vy ** 2 + 2 * gravity * (initial_height - landing_height))) / gravity


def maximum_height(speed, angle, gravity, initial_height=0):
    position(speed, angle, gravity, 0, initial_height)  # validate inputs
    _, vy = velocity_components(speed, angle)
    return initial_height + vy ** 2 / (2 * gravity)


def horizontal_range(speed, angle, gravity, initial_height=0, landing_height=0):
    vx, _ = velocity_components(speed, angle)
    return vx * flight_time(speed, angle, gravity, initial_height, landing_height)


def target_reached(landing_x, target_x, tolerance):
    """A target is reached when the landing point lies within its tolerance in meters."""
    if not all(math.isfinite(value) for value in (landing_x, target_x, tolerance)) or tolerance < 0:
        raise ValueError("Coordinates must be finite and tolerance nonnegative")
    return abs(landing_x - target_x) <= tolerance
