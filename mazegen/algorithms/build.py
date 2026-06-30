"""Module containing the maze construction algorithms."""

import random
import time
from typing import List, Optional, Tuple, Callable, Dict

from mazegen.core.models import Maze, Cell, Direction


def generate_perfect_maze(
    maze: Maze,
    start_x: int = 0,
    start_y: int = 0,
    animate_func: Optional[Callable[[Maze], None]] = None,
    delay: float = 0.03
) -> None:
    """Generates a perfect maze using randomized depth-first search.

    This function uses a stack-based backtracking approach to carve out
    paths by removing walls between adjacent cells. Cells that are
    pre-marked (like the '42' pattern) are skipped and left as blocks.

    Args:
        maze (Maze): The main maze object containing the cell grid.
        start_x (int, optional): Starting X coordinate. Defaults to 0.
        start_y (int, optional): Starting Y coordinate. Defaults to 0.
        animate_func (Optional[Callable[[Maze], None]], optional):
            Callback function to render the maze. Defaults to None.
        delay (float, optional): Time in seconds to pause between
            animation frames. Defaults to 0.03.

    Returns:
        None
    """
    visited: set[Tuple[int, int]] = set()

    for y in range(maze.height):
        for x in range(maze.width):
            if maze.grid[y][x].is_42:
                visited.add((x, y))

    stack: List[Cell] = []
    start_cell: Optional[Cell] = maze.get_cell(start_x, start_y)

    if not start_cell:
        return

    visited.add((start_cell.x, start_cell.y))
    stack.append(start_cell)

    opposites: Dict[Direction, Direction] = {
        Direction.N: Direction.S,
        Direction.S: Direction.N,
        Direction.E: Direction.W,
        Direction.W: Direction.E
    }

    moves: Dict[Direction, Tuple[int, int]] = {
        Direction.N: (0, -1),
        Direction.S: (0, 1),
        Direction.E: (1, 0),
        Direction.W: (-1, 0)
    }

    while stack:
        current: Cell = stack[-1]
        unvisited_neighbors: List[Tuple[Direction, int, int]] = []

        for direction, (dx, dy) in moves.items():
            nx, ny = current.x + dx, current.y + dy
            if 0 <= nx < maze.width and 0 <= ny < maze.height:
                if (nx, ny) not in visited:
                    unvisited_neighbors.append((direction, nx, ny))

        if unvisited_neighbors:
            direction, nx, ny = random.choice(unvisited_neighbors)
            next_cell: Optional[Cell] = maze.get_cell(nx, ny)

            if next_cell:
                current.remove_wall(direction)
                next_cell.remove_wall(opposites[direction])

                visited.add((nx, ny))
                stack.append(next_cell)

                if animate_func:
                    print("\033[2J\033[H", end="")
                    animate_func(maze)
                    time.sleep(delay)
        else:
            stack.pop()
            if animate_func:
                print("\033[2J\033[H", end="")
                animate_func(maze)
                time.sleep(delay / 2)


def apply_42_pattern(maze: Maze) -> None:
    """Embeds the '42' shape inside the center of the maze.

    The pattern is drawn by marking specific cells' `is_42` attribute
    to True. This tells the generation algorithm to treat these cells
    as visited, preventing it from carving paths through the logo.

    Args:
        maze (Maze): The maze object to modify.

    Returns:
        None
    """
    start_x = (maze.width - 7) // 2
    start_y = (maze.height - 5) // 2

    pattern = [
        (0, 0), (2, 0), (0, 1), (2, 1),
        (0, 2), (1, 2), (2, 2), (2, 3),
        (2, 4), (4, 0), (5, 0), (6, 0),
        (6, 1), (4, 2), (5, 2), (6, 2),
        (4, 3), (4, 4), (5, 4), (6, 4)
    ]

    for dx, dy in pattern:
        cell = maze.get_cell(start_x + dx, start_y + dy)
        if cell:
            cell.is_42 = True
