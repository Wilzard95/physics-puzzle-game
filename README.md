# Physics Puzzle Game

An educational puzzle game about projectile motion. Adjust the launch angle and initial speed, watch the trajectory, and try to land on the target. The game was created to explore Python programming and classical physics through interactive experiments.

## Features

- Ten playful challenges, from golf and football to a moving helicopter and a wandering pigeon.
- Analytically calculated trajectories, predicted range, maximum height and flight time.
- Feedback on each attempt and brief explanations of physical concepts.
- An educational assistant that offers conceptual physics hints.
- Mouse and keyboard controls, with no downloaded images or assets.

## Technologies

- Python 3 and Pygame 2.6.1; Python's standard `math` and `unittest` modules.
- No external physics engine or online AI service is required.

Use the mouse to adjust angle (0–90 degrees) and speed (5–23 m/s) with the minus and plus buttons. Select **Launch** to fire; controls are locked during flight. **Reset** restores the initial settings and clears attempts, including during flight. The target distance is shown below the scene; after landing, launch again or adjust the settings for another attempt.

Keyboard controls: left/right arrows adjust angle, down/up arrows adjust speed, Space launches, R resets, N advances after success, G changes gravity in level 4, and H requests a hint.

## Physics Assistant

Select **Hint** or press H to cycle through explanations about motion, gravity, angles, and the current level. The hints do not reveal winning angle or speed values. A separate search function remains available to the automated tests to verify that levels can be solved; it is not used to reveal answers in the game.

Ten scenes feature golf, football, a ranch, a pig's picnic, helicopter delivery, a duck snack delivery, a bouncing bakery, a floating cat cafe, a panda picnic and pigeon post. Complete a level to unlock **Next Level**. In level 4, **Change gravity** alternates between Mars and Moon values (3.71 and 1.62 m/s²). Reset restarts the current level. In the ranch level, predicted flight values describe the unobstructed path; collision uses a point projectile and stops the actual flight. A trajectory can leave the visible scene at low gravity.

Later levels have platforms and targets that move horizontally, vertically or in both directions, at different rates. The launch position and height are captured on release. For ground targets, the game checks the target's position at landing. For airborne targets, the projectile must cross the target's horizontal position within one meter of its height; a fixed time search and bisection estimate the crossing independently of frame rate. After a successful airborne delivery the target remains at the contact position until the next attempt. In these levels the panel's predicted flight describes the path to the ground even when a hit stops the flight earlier. The selected launch velocity is measured relative to the ground; platform velocity is not added.

## Physics model

The idealized physics model uses analytical projectile equations, constant gravity and no air resistance. For initial speed `v`, angle `θ`, height `y0`, gravity `g`, and time `t`, the positions are `x = v cos(θ) t` and `y = y0 + v sin(θ) t − ½ g t²`. Flight time is found from the vertical equation at ground level. Ground targets use a one-meter landing tolerance; airborne targets use the horizontal-crossing rule described above. The displayed object is shifted upward so it visually rests on the ground; its path is calculated in meters separately from pixels.

Run the physics tests with `.\.venv\Scripts\python.exe -m unittest discover -s tests -v`.

## Installation and running

In the Visual Studio Code terminal, from this project's folder:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

Select `.venv\Scripts\python.exe` as the Python interpreter in VS Code if running from the editor. Close the window using its close button.

On macOS or Linux, use `python3 -m venv .venv`, then `.venv/bin/python -m pip install -r requirements.txt` and `.venv/bin/python main.py`.

## Project structure

- `main.py` and `scenes.py`: window, rendering, illustrations and input.
- `game.py` and `levels.py`: game states, collision and level settings.
- `physics.py`: projectile equations in SI units.
- `assistant.py`: solution search and hint text.
- `tests/`: unit tests; `docs/`: development notes.

## Known limitations and future improvements

Wall collisions use a point projectile even though the drawn ball has a visible radius. Trajectories can leave the visible scene, particularly at low gravity; predicted values remain available. Future improvements could include adjustable view scaling, additional challenges, richer feedback and saved progress.

## Acknowledgments

Created as a final project for Stanford Code in Place X. The course inspired the learning project; this game is independently developed.
