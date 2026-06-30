# A-Maze-ing

_This project has been created as part of the 42 Curriculum by **kmatejak** and **wesobiec**._

## Forewords

> Mazes have fascinated humans for thousands of years. From the legendary **Labyrinth of Knossos** in Greek mythology — built by Daedalus to imprison the Minotaur — to modern puzzle books and video games, mazes have always symbolized mystery, challenge, and clever design. In computer science, maze generation is more than just fun: it’s a practical application of algorithms, randomness, and graph theory. Some famous algorithms used for maze generation — like Prim’s, Kruskal’s, or the recursive backtracker — are also used in real-world problems like network design or procedural content generation. Interestingly, perfect mazes (with one unique path between any two points) are directly related to spanning trees in graph theory. Building a maze, especially one you can visualize and share, is a great way to explore how computers can create structure from chaos — and have a bit of fun while doing it.

> _A labyrinth is not a place to be lost, but a path to be found._ — Anonymous

---

## Description

**A-Maze-ing** is a Python-based procedural maze generator, solver, and visualizer. The goal of this project is to explore graph theory, algorithm design, and UI rendering by generating dynamic mazes from a configuration file. It features a standalone, highly reusable maze generation engine and an environment agnostic approach (but only if it is Linux) to interact with the maze via system console. In addition to automatically solving the given maze, the user can also solve the puzzle on their own.

---

## Configuration File Format

The program reads a plain .txt file containing `KEY=VALUE` pairs. Lines starting with `#` are ignored.

**Mandatory Keys:**

* `WIDTH` : Maze width (Integer: 11 to 23).
* `HEIGHT`: Maze height (Integer: 9 to 20).
* `ENTRY` : Entry coordinates in `x,y` format (e.g., `0,1`). _Cannot be inside the 42 pattern._
* `EXIT`  : Exit coordinates in `x,y` format (e.g., `19,19`). _Cannot be inside the 42 pattern._
* `OUTPUT_FILE`: Name of the .txt file where the hexadecimal representation will be saved.
* `PERFECT`: `True` for a perfect maze (one unique path), `False` for a regular maze (multiple paths/loops). _In the current version of A-Maze-ing, only the value_ `True` _is supported for this field._

**Example (`config.txt`):**

```text
# Maze Configuration
WIDTH=23
HEIGHT=20
ENTRY=0,0
EXIT=23,20
OUTPUT_FILE=maze_out.txt
PERFECT=True
SEED=42
```

---

## Instructions

### Prerequisites

* Python 3.13+
* A virtual environment (e.g. `venv`) is highly recommended.

### Makefile Commands

We provided a Makefile to automate standard tasks:

```bash
make install  # Installs the required dependencies (including our custom mazegen package)
make run      # Execute the main script using the default configuration file
make debug    # Run the main script in debug mode using Python’s built-in debugger
make lint     # Runs flake8 and mypy with strict typing checks
make clean    # Removes Python cache and temporary files
```

### Manual Execution

```bash
python3 a_maze_ing.py config.txt
```

**UI Controls:**

* `[ g ]` : Play the **g**ame and solve the maze by your own
* `[ a ]` : **A**nimate maze re-generation (with default values)
* `[ r ]` : **R**egenerate the maze and automatically solve it
* `[ c ]` : Print available **c**olors to choose
* `[ p ]` : Show the **p**ath, solution
* `[ q ]` : Safely **q**uit the application

---

## Code Reusability & Distribution (.whl)

To comply with the project's reusability constraints, the core maze logic is strictly decoupled from the parsing and graphical display. We have packaged the algorithm into a standalone, installable Python module named `mazegen`.

### 1. Building the Package
You can build the distributable Wheel (`.whl`) package directly from the source code. Run the following commands in the root directory of the project:
```bash
python3 -m build

###to install the package
pip install dist/mazegen-1.0.0-py3-none-any.whl

### Reusability Example
from mazegen.core.models import Maze

maze = Maze(width=20, height=20, entry=(0, 0), exit_pos=(19, 19))

maze.generate()

shortest_path = maze.solve()

print(f"Maze generated successfully! Dimensions: {maze.width}x{maze.height}")
if shortest_path:
    print(f"Shortest path found! It takes {len(shortest_path)} steps.")
```

## Resources

* [Breadth-First Search in Python](https://www.datacamp.com/tutorial/breadth-first-search-in-python)
* [match case statement](https://www.geeksforgeeks.org/python/python-match-case-statement/)
* [f-strings format hexadecimal](https://blog.finxter.com/f-string-python-hex-oct-and-bin-efficient-number-conversions/)

> ```python
> x = 255
> hex_string = f"x in hex is: {x:X}"
> print(hex_string)  # Output: "x in hex is: FF"
> ```

## Credentials

Our Github accounts:

* [kmatejak](https://github.com/kMatejak)
* [wesobiec](https://github.com/Werka0202)
