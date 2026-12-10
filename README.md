# MoonLab P0: Lunar Rover 101

## Project Overview

MoonLab P0 is a beginner robotics learning project that introduces Python through a small 2D rover simulation. The rover moves on a hand-authored 5x5 grid, stops before entering obstacles or leaving the map, records the positions it reaches, and visualizes the route with Matplotlib.

This repository documents a sequence of incremental exercises rather than a complete autonomous navigation system. It is intended to demonstrate foundational programming, testing, and reproducibility habits for a future robotics portfolio.

![MoonLab rover path](results/rover_path.png)

## Learning Objectives

The project progressively introduces:

- variables, coordinates, printing, and tuple unpacking;
- 2D Python lists and row-column indexing;
- conditional logic for boundary and obstacle checks;
- reusable functions with multiple parameters and return values;
- `for` loops, direction tuples, state updates, and trajectory recording;
- basic movement statistics;
- 2D visualization with Matplotlib;
- non-interactive testing and reproducible project setup.

The numbered scripts show the learning sequence:

| File | Focus |
|---|---|
| `rover_01.py` | Coordinate variables and basic movement |
| `rover_02.py` | A 5x5 grid and neighboring-cell checks |
| `rover_03.py` | Boundary and obstacle handling |
| `rover_04.py` | A reusable `move()` function |
| `rover_05.py` | Looped commands, trajectory recording, and statistics |
| `rover_06.py` | Final script with map and path visualization |

## Features

- A deterministic 5x5 synthetic map encoded as a 2D list.
- Four-direction movement using `(dr, dc)` increments.
- Boundary checks before reading a target cell.
- Obstacle detection before updating the rover position.
- A reusable movement function with a consistent three-value result.
- A recorded path containing the start position and successful moves only.
- Attempt, success, and failure counts printed to the terminal.
- A 300 DPI PNG showing the terrain, rover path, start point, and end point.

## Grid Map and Motion Model

The map uses `0` for traversable cells and `1` for obstacles:

```text
0 0 0 1 0
0 0 1 0 0
0 0 1 0 0
0 0 0 0 1
0 0 0 0 0
```

Coordinates are written as `(row, col)`. The direction tuples are:

```python
right = (0, 1)
down = (1, 0)
left = (0, -1)
up = (-1, 0)
```

For each command, `move(grid, row, col, dr, dc)` calculates a candidate position and returns:

1. the final row;
2. the final column;
3. a status string.

The candidate position must satisfy `0 <= row < rows` and `0 <= col < cols`. If it is outside the map, the rover keeps its current position. If the target cell is an obstacle, the rover also keeps its current position. Only a valid traversal updates the position.

## Repository Structure

```text
P0_moon_rover_101/
|-- README.md
|-- requirements.txt
|-- .gitignore
|-- rover_01.py
|-- rover_02.py
|-- rover_03.py
|-- rover_04.py
|-- rover_05.py
|-- rover_06.py
`-- results/
    `-- rover_path.png
```

`rover_06.py` is the entry point for the completed learning example. Earlier scripts remain in the repository as the learning history.

## Installation and Usage

The verified development environment uses Python 3.13 and Matplotlib 3.11.2. From PowerShell in this directory:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe rover_06.py
```

The script prints the movement sequence and final statistics, saves the figure to `results/rover_path.png`, and then opens a Matplotlib window.

For a non-interactive test on a machine without a display, set the Agg backend before running:

```powershell
$env:MPLBACKEND = "Agg"
.\.venv\Scripts\python.exe rover_06.py
Remove-Item Env:MPLBACKEND
```

The current Matplotlib version emits a warning when `plt.show()` is called with the Agg backend. The PNG is still saved before `plt.show()`.

## Demonstration Results

The current deterministic command sequence produces:

- **Map:** 5x5 synthetic grid;
- **Start:** `(0, 0)`;
- **End:** `(4, 4)`;
- **Movement attempts:** 10;
- **Successful moves:** 8;
- **Obstacle intercepts:** 1;
- **Boundary intercepts:** 1;
- **Path length:** 8 grid steps.
- **Recorded trajectory:** 9 positions, including the start.

Recorded path:

```text
[(0, 0), (1, 0), (2, 0), (3, 0), (3, 1),
 (3, 2), (3, 3), (4, 3), (4, 4)]
```

The generated demonstration image is a 1800x1800 PNG with approximately 300 DPI metadata. These values describe one scripted example, not a benchmark or a scientific navigation experiment.

## Limitations

- The terrain is a small, hand-authored synthetic map.
- Movement commands are designed manually; there is no automatic path planning or route search.
- The rover has no sensors, uncertainty model, localization, dynamics, energy model, or time simulation.
- The map is static, and only one rover is represented.
- The project does not model lunar terrain, wheel-soil interaction, or real rover hardware.
- A successful path in this simulation is not evidence of safe or autonomous operation in a real environment.

## Future Work

Possible extensions include larger maps, automated boundary and obstacle tests, path-search algorithms, generated terrain, animated trajectories, and clearer execution summaries. Any such extension should preserve the distinction between a synthetic educational simulation and physical validation.

## AI Assistance Disclosure

This project was developed through a mentored learning workflow. The learner wrote and iterated on the Python exercises. An AI coding assistant supported environment setup, repeated execution checks, image and repository verification, preparation of the publication files, and Git installation. The learner should review this README and confirm that all descriptions and disclosures match their own record of the work before publishing.
