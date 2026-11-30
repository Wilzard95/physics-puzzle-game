# Physics Puzzle Game

An educational puzzle game about projectile motion. Adjust the launch angle and initial speed, watch the trajectory, and try to land on the target. The game was created to explore Python programming and classical physics through interactive experiments.

## Features

- Five progressively introduced challenges, including a wall, different gravity and an elevated launch.
- Analytically calculated trajectories, predicted range, maximum height and flight time.
- Feedback on each attempt and brief explanations of physical concepts.
- A computational search assistant that offers gradual hints.
- Mouse and keyboard controls, with no downloaded images or assets.

## Technologies

- Python 3 and Pygame 2.6.1; Python's standard `math` and `unittest` modules.
- No external physics engine or online AI service is required.

Use the mouse to adjust angle (0–90 degrees) and speed (5–23 m/s) with the minus and plus buttons. Select **Launch** to fire; controls are locked during flight. **Reset** restores the initial settings and clears attempts, including during flight. The target distance is shown below the scene; after landing, launch again or adjust the settings for another attempt.

Keyboard controls: left/right arrows adjust angle, down/up arrows adjust speed, Space launches, R resets, N advances after success, G changes gravity in level 4, and H requests a hint.

## Physics Assistant

Select **Hint** or press H for guidance. The assistant searches the permitted integer speeds and angles using the current level, height, gravity, target tolerance, and wall collision rules. It selects a valid pair near the current settings: one m/s of speed change is weighted like five degrees of angle change, with landing error used to break ties. Initially it gives a directional hint; after three launches in the current level it can give a specific pair. If no valid pair exists within the controls, it says so. This is a rule-based computational search, not a machine learning model or an external AI service.

Five levels introduce distance, a wall, gravity and an elevated launch. Complete a level to unlock **Next Level**. In level 4, **Change gravity** cycles through Earth, Mars and Moon values (9.81, 3.71 and 1.62 m/s²). Reset restarts the current level. In the wall level, predicted flight values describe the unobstructed path; collision uses a point projectile and stops the actual flight. A trajectory can leave the visible scene at low gravity. Comparisons use the predicted values and separate launches.

## Physics model

The idealized physics model uses analytical projectile equations, constant gravity and no air resistance. For initial speed `v`, angle `θ`, height `y0`, gravity `g`, and time `t`, the positions are `x = v cos(θ) t` and `y = y0 + v sin(θ) t − ½ g t²`. Flight time is found from the vertical equation at ground level. The target is reached if the landing point is within 1 meter of its center. The displayed ball is shifted upward by its radius so it visually rests on the ground; its path is calculated in meters separately from pixels.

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

- `main.py`: window, rendering and input.
- `game.py` and `levels.py`: game states, collision and level settings.
- `physics.py`: projectile equations in SI units.
- `assistant.py`: solution search and hint text.
- `tests/`: unit tests; `docs/`: development notes.

## Known limitations and future improvements

Wall collisions use a point projectile even though the drawn ball has a visible radius. The assistant searches integer settings only. Trajectories can leave the visible scene, particularly at low gravity; predicted values remain available. Future improvements could include adjustable view scaling, additional challenges, richer feedback and saved progress.

## Acknowledgments

Created as a final project for Stanford Code in Place X. The course inspired the learning project; this game is independently developed.
