"""The challenges and their educational messages, in SI units."""

LEVELS = [
    {"name": "First Launch", "target": 50, "gravity": 9.81, "height": 0,
     "tip": "At equal heights, 45 degrees maximizes range for a fixed speed."},
    {"name": "Changing Distance", "target": 52, "gravity": 9.81, "height": 0,
     "tip": "Increasing launch speed increases range at a fixed angle."},
    {"name": "Over the Wall", "target": 50, "gravity": 9.81, "height": 0,
     "wall": (23, 25, 8), "tip": "A higher arc can clear a wall, but also changes range."},
    {"name": "Different Gravity", "target": 50, "gravity": 9.81, "height": 0,
     "tip": "Lower gravity increases flight time for the same launch."},
    {"name": "Elevated Launch", "target": 50, "gravity": 9.81, "height": 5,
     "tip": "An elevated start changes flight time and landing range."},
]
