"""Core data structures and base logic for the maze generator.

This module contains the fundamental building blocks of the maze,
including the bitwise direction mapping, the individual cell structure,
and the main Maze class that acts as an orchestrator for generation
and solving.
"""

from enum import IntEnum
from typing import List, Optional, Tuple, Callable


class Direction(IntEnum):
    """Enumeration representing bitwise wall directions.

    Uses powers of 2 so that any combination of walls results in a unique
    integer sum from 0 (no walls) to 15 (all walls).

    Attributes:
        N (int): North wall, value 1 (0001).
        E (int): East wall, value 2 (0010).
        S (int): South wall, value 4 (0100).
        W (int): West wall, value 8 (1000).
    """
    N = 1
    E = 2
    S = 4
    W = 8


class Cell:
    """Represents a single cell within the maze grid.

    Attributes:
        x (int): The X coordinate (column) of the cell.
        y (int): The Y coordinate (row) of the cell.
        walls (int): A bitmask representing the current walls. Defaults to 15
            (all walls intact).
        is_42 (bool): A flag indicating if the cell is part of the '42'
            pattern logo.
    """

    def __init__(self, x: int, y: int) -> None:
        """Initializes a new Cell with all walls intact.

        Args:
            x (int): The X coordinate of the cell.
            y (int): The Y coordinate of the cell.
        """
        self.x = x
        self.y = y
        self.walls = 15
        self.is_42 = False

    def remove_wall(self, direction: Direction) -> None:
        """Removes a wall in the specified direction using bitwise operations.

        Applies a bitwise AND with the bitwise NOT of the direction's value
        to accurately flip only the targeted bit to 0.

        Args:
            direction (Direction): The direction of the wall to remove.
        """
        self.walls &= ~direction.value

    def has_wall(self, direction: Direction) -> bool:
        """Checks if a wall exists in the specified direction.

        Applies a bitwise AND. If the result is non-zero, the wall exists.

        Args:
            direction (Direction): The direction to check.

        Returns:
            bool: True if the wall exists, False otherwise.
        """
        return (self.walls & direction.value) != 0


class Maze:
    """Represents the complete maze structure with encapsulated logic.

    Attributes:
        width (int): The width (number of columns) of the maze.
        height (int): The height (number of rows) of the maze.
        entry (Optional[Tuple[int, int]]): The (x, y) coordinates of the
            entrance.
        exit (Optional[Tuple[int, int]]): The (x, y) coordinates of the exit.
        grid (List[List[Cell]]): A 2D list containing all Cell instances.
    """

    def __init__(self,
                 width: int,
                 height: int,
                 entry: Optional[Tuple[int, int]] = None,
                 exit_pos: Optional[Tuple[int, int]] = None) -> None:
        """Initializes the maze grid with fully walled cells.

        Args:
            width (int): The total number of columns in the maze.
            height (int): The total number of rows in the maze.
            entry (Optional[Tuple[int, int]], optional): Entrance coordinates.
                Defaults to None.
            exit_pos (Optional[Tuple[int, int]], optional): Exit coordinates.
                Defaults to None.
        """
        self.width = width
        self.height = height
        self.entry = entry
        self.exit = exit_pos
        self.grid = [
            [Cell(x, y) for x in range(width)] for y in range(height)
        ]

    def get_cell(self, x: int, y: int) -> Optional[Cell]:
        """Retrieves a cell by its coordinates, verifying bounds.

        Args:
            x (int): The X coordinate (column) to look up.
            y (int): The Y coordinate (row) to look up.

        Returns:
            Optional[Cell]: The Cell object if coordinates are within bounds,
                None otherwise.
        """
        if 0 <= x < self.width and 0 <= y < self.height:
            return self.grid[y][x]
        return None

    def generate(self, animate_func: Optional[Callable] = None) -> None:
        """Executes the maze generation sequence dynamically.

        Utilizes a late-import strategy for the generation algorithms to
        prevent circular import errors while maintaining clean encapsulation.
        Applies the '42' pattern mask before running the perfect generator.

        Args:
            animate_func (Optional[Callable], optional): A callback function
                to render the maze step-by-step. Defaults to None.
        """
        from mazegen.algorithms.build import (
            apply_42_pattern,
            generate_perfect_maze
        )
        apply_42_pattern(self)
        generate_perfect_maze(self, animate_func=animate_func)

    def solve(self) -> Optional[List[Tuple[int, int]]]:
        """Finds the shortest path from the entry to the exit.

        Utilizes a late-import strategy for the BFS solving algorithm.

        Returns:
            Optional[List[Tuple[int, int]]]: A list of (x, y) coordinates
                representing the shortest path, or None if no valid entry/exit
                exists or path is blocked.
        """
        from mazegen.algorithms.solve import bfs

        if not self.entry or not self.exit:
            return None
        return bfs(self, self.entry, self.exit)
