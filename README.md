# MoonLab P0 — Lunar Rover 101

*Robotics Programming · Grid-Based Simulation · Motion Control*

![Python 3.13.17](https://img.shields.io/badge/Python-3.13.17-3776AB?logo=python&logoColor=white)
![Matplotlib 3.11.2](https://img.shields.io/badge/Matplotlib-3.11.2-11557C?logo=matplotlib&logoColor=white)
![2D Grid Simulation](https://img.shields.io/badge/2D_Grid-Simulation-4C6B8A)

[Overview](#overview) · [Highlights](#project-highlights) · [Motion Model](#grid-map-and-motion-model) · [Workflow](#motion-validation-workflow) · [Roadmap](#implementation-roadmap) · [Results](#demonstration-results) · [Reproduction](#installation-and-reproduction) · [Project Progression](#project-progression)

## Overview

MoonLab P0 — Lunar Rover 101 is a foundational robotics programming project focused on grid-based rover simulation, motion control, movement validation, and trajectory visualization. A rover moves on a hand-authored 5×5 grid under a preset direction sequence, rejects movement outside the grid or into obstacles, records the positions it reaches, and renders the route with Matplotlib.

The project is a deterministic programming simulation rather than an autonomous navigation system, an original path-planning algorithm, or a formal research benchmark.

![Deterministic five-by-five rover simulation showing obstacles, recorded path, start, and end positions](results/rover_path.png)

*Figure 1. Deterministic movement demonstration on the archived 5×5 synthetic grid. The rover starts at `(0, 0)`, executes a fixed command sequence, and ends at `(4, 4)`. This is a scripted functional result, not an automatic path search or a real lunar navigation experiment.*

## Project Highlights

| Demonstration metric | Verified value |
|---|---:|
| Grid size | **5 × 5** |
| Movement attempts | **10** |
| Successful moves | **8** |
| Obstacle rejections | **1** |
| Boundary rejections | **1** |
| Recorded trajectory positions | **9** |
| Path length | **8 grid steps** |
| Incremental Python scripts | **6** |

These values describe one deterministic, hand-scripted demonstration. They are not planner success rates, obstacle-reliability estimates, or real navigation performance measurements.

## Core Capabilities

- Two-dimensional grid representation with nested Python lists.
- Four-direction movement using `(dr, dc)` increments.
- Coordinate-based state updates in `(row, col)` form.
- Boundary validation before reading a target cell.
- Obstacle detection using binary cell values.
- A reusable `move()` function that returns the resulting position and status.
- Trajectory recording for successful moves only.
- Basic statistics for attempts, successful moves, and failed moves.
- Matplotlib visualization of terrain, path, start, and end positions.

## Grid Map and Motion Model

The grid is a static 5×5 synthetic map. `0` marks a traversable cell and `1` marks an obstacle:

```text
0 0 0 1 0
0 0 1 0 0
0 0 1 0 0
0 0 0 0 1
0 0 0 0 0
```

Coordinates use `(row, col)`, with row increasing downward and column increasing to the right. The four cardinal direction vectors are:

```python
right = (0, 1)
down = (1, 0)
left = (0, -1)
up = (-1, 0)
```

For each command, `move(grid, row, col, dr, dc)` computes the candidate state:

$$
\text{next\\\_row} = \text{row} + dr, \qquad
\text{next\\\_col} = \text{col} + dc
$$

A move is accepted only when `0 <= next_row < rows`, `0 <= next_col < cols`, and `grid[next_row][next_col] != 1`. The function returns a three-value tuple:

| Outcome | Return value |
|---|---|
| Candidate outside the grid | `(row, col, "Out of boundary")` |
| Target cell is an obstacle | `(row, col, "Obstacle detected")` |
| Target cell is traversable | `(next_row, next_col, "Move successfully")` |

This is a discrete state-transition model for grid motion. It does not represent vehicle dynamics, sensing, localization, or continuous-time control.

## Motion Validation Workflow

The final script separates movement validation inside `move()` from state unpacking and trajectory recording in the main loop:

```mermaid
flowchart TD
    S["Main loop: initialize row=0, col=0, path=[(row, col)]"] --> A["Main loop: read next direction (dr, dc)"]
    A --> B["Main loop: save old_position = (row, col)"]
    B --> C["Call move(grid, row, col, dr, dc)"]
    C --> D["move(): compute candidate position"]
    D --> E{"move(): candidate inside grid bounds?"}
    E -- "No" --> F["move(): return old position and Out of boundary"]
    E -- "Yes" --> G{"move(): target cell contains an obstacle (1)?"}
    G -- "Yes" --> H["move(): return old position and Obstacle detected"]
    G -- "No" --> P["move(): return candidate position and Move successfully"]
    F --> I["Main loop: unpack returned row, col, status"]
    H --> I
    P --> I
    I --> J{"Main loop: position differs from old_position?"}
    J -- "Yes" --> K["Main loop: append new position to path"]
    J -- "No" --> L["Main loop: keep trajectory unchanged"]
    K --> N{"More commands?"}
    L --> N
    N -- "Yes" --> A
    N -- "No" --> O["Compute statistics and visualize path"]
```

A rejected move returns the unchanged coordinates, so the main loop does not append a new position to the trajectory. The loop still counts the command as an attempt and prints the returned status.

## Implementation Roadmap

The repository preserves the original incremental scripts. Each file represents a distinct stage of the implementation, while `rover_06.py` is the final runnable entry point.

| Development stage | File | Implemented capability |
|---|---|---|
| 1 | `rover_01.py` | Coordinate variables, arithmetic movement, and printed position updates |
| 2 | `rover_02.py` | 5×5 `grid` construction, row-column indexing, neighbor inspection, and cell assignment |
| 3 | `rover_03.py` | Candidate-position calculation, ordered boundary and obstacle checks, and state preservation on rejection |
| 4 | `rover_04.py` | Reusable `move()` function with five parameters and a three-value return tuple |
| 5 | `rover_05.py` | Direction tuples, command list, `for`-loop execution, `path.append()`, and movement statistics |
| 6 | `rover_06.py` | Final entry point integrating movement execution, statistics, and Matplotlib visualization |

## Demonstration Results

The archived scenario starts at `(0, 0)` and executes the following fixed command sequence:

```text
up, down, down, down, right, right, right, right, down, right
```

The final position is `(4, 4)`. The scenario records 10 movement attempts, 8 successful moves, one obstacle rejection, one boundary rejection, a path length of 8 grid steps, and 9 recorded trajectory positions including the start:

```text
[(0, 0), (1, 0), (2, 0), (3, 0), (3, 1),
 (3, 2), (3, 3), (4, 3), (4, 4)]
```

The archived figure is a 1800×1800 PNG with approximately 300 DPI metadata. It is a deterministic result for this example, not a benchmark of planning performance.

## Repository Structure

```text
P0_moon_rover_101/
├── README.md
├── requirements.txt
├── .gitignore
├── rover_01.py
├── rover_02.py
├── rover_03.py
├── rover_04.py
├── rover_05.py
├── rover_06.py
└── results/
    └── rover_path.png
```

`rover_06.py` is the final runnable entry point. `rover_01.py` through `rover_05.py` are retained as the historical progression of the implementation. `requirements.txt` pins the only direct third-party dependency, Matplotlib 3.11.2.

## Installation and Reproduction

Validated environment: Python 3.13.17 with Matplotlib 3.11.2 on Windows.

> **Preserve the archived result.** `rover_06.py` writes to `results/rover_path.png` relative to the script and overwrites an existing file at that path. To keep the archived figure unchanged, copy the project to a separate working directory before running the script.

### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe rover_06.py
```

### Non-interactive run with Agg

```powershell
$env:MPLBACKEND = "Agg"
.\.venv\Scripts\python.exe rover_06.py
Remove-Item Env:MPLBACKEND
```

Matplotlib 3.11.2 emits a non-interactive warning when `plt.show()` is called with the Agg backend. The figure is saved before `plt.show()`. In an isolated copy, this run reproduced the archived PNG pixel-for-pixel.

### macOS and Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python rover_06.py
```

The macOS/Linux commands use the same relative paths and pinned dependency, but they were not executed on macOS or Linux during this project's Windows-based validation.

## Limitations

- The terrain is a small, hand-authored 5×5 synthetic map.
- Movement commands are manually defined; the project has no automatic path search or planning capability.
- The model has no sensor, localization, uncertainty, dynamics, energy, or time model.
- The map is static and contains one rover.
- The project does not validate real lunar terrain, wheel-soil interaction, or rover hardware.
- The results are a deterministic functional demonstration, not a navigation benchmark or statistical performance study.

## Project Progression

MoonLab P0 establishes the foundations used across the later MoonLab projects: grid modeling, coordinate-based state updates, boundary and obstacle validation, trajectory recording, and basic visualization. [MoonLab P1 — Lunar Rover SafeRoute](https://github.com/zhenzhanghe/moonlab-rover-saferoute) develops these ideas in a separate research project focused on automatic path search, risk-weighted cost, multi-map experiments, and statistical analysis.

| Aspect | MoonLab P0 — Lunar Rover 101 | MoonLab P1 — Lunar Rover SafeRoute |
|---|---|---|
| Project scope | Foundational grid simulation and motion validation | Risk-aware path-planning research project |
| Movement | Preset direction sequence with `move()` validation | BFS, Dijkstra, and A* path search |
| Risk model | Binary traversable and obstacle cells | Synthetic risk-weighted movement cost |
| Evaluation | One deterministic scripted demonstration | Multi-map benchmarking, sensitivity analysis, and statistical comparisons |
| Published outputs | Terminal statistics and one path figure | CSV data, research figures, and an English scientific report |

P0's results and limitations apply only to the 5×5 scripted demonstration above. P1 maintains its own algorithms, experiments, data, and conclusions.
