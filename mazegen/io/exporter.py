#!/usr/bin/env python3
"""Module for create output file."""

from typing import Optional, List, Tuple, Dict
from mazegen.core.models import Maze, Cell


def update_output_file(output_file: str | None,
                       maze: Maze,
                       path: Optional[List[Tuple[int, int]]]) -> None:
    """
    Parses the cell matrix into a hexadecimal bitmask layout and writes the
    maze layout, entry/exit coordinates, and path directions to the output
    file.
    Args:
        output_file: Name of the file to save the result
        maze: The Maze object
        path: Result path
    Returns:
        None
    Raises:
        ValueError: if any arguent is None
        FileNotFoundError: if file not found
        PermissionError: if file has wrong permissions
    """
    try:
        if maze.grid is None:
            raise ValueError("update_output_file: `grid` cannot be None")
        if path is None:
            raise ValueError("update_output_file: `path` cannot be None")
        if output_file is None:
            raise ValueError("update_output_file: `output_file` "
                             + "cannot be None")
        grid: List[List[Cell]] = maze.grid
        with open(output_file, "w", encoding="utf-8") as file:
            for y in range(maze.height):
                hex_line: str = ""
                for x in range(maze.width):
                    value = grid[y][x].walls
                    hex_line += f"{value:X}"
                hex_line += "\n"
                file.write(hex_line)
            file.write("\n")
            if (maze.entry and maze.exit):
                file.write(f"{maze.entry[0]},{maze.entry[1]}\n")
                file.write(f"{maze.exit[0]},{maze.exit[1]}\n")
            else:
                raise ValueError("Entry or exit position failed "
                                 + "when transcribed to output file.")
            written_path: str = ""
            direction: Dict[Tuple[int, int], str] = {
                (0, -1): "N",
                (0, 1): "S",
                (1, 0): "E",
                (-1, 0): "W"
            }
            for i in range(len(path) - 1):
                move = (path[i + 1][0] - path[i][0],
                        path[i + 1][1] - path[i][1])
                written_path += direction[move]
            written_path += "\n"
            file.write(written_path)
    except (FileNotFoundError, PermissionError, ValueError) as e:
        print("[[ ERROR ]]", e)
        exit()
