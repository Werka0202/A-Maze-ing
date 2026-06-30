"""Module for shortest path in a maze using Breadth-First Search."""

from collections import deque
from typing import List, Optional, Tuple, Dict

from mazegen.core.models import Maze, Direction


def bfs(
    maze: Maze,
    start: Tuple[int, int],
    end: Tuple[int, int]
) -> Optional[List[Tuple[int, int]]]:
    """Finds the shortest path between
    start and end using Breadth-First Search.

    This algorithm explores the maze level by level (radiating outwards from
    the start), ensuring that the first time the destination is reached, the
    path taken is mathematically the shortest possible one. It utilizes a
    `deque` as a FIFO queue for O(1) pop operations.

    Args:
        maze (Maze): The maze object containing the grid and walls.
        start (Tuple[int, int]): The starting coordinates (x, y).
        end (Tuple[int, int]): The destination coordinates (x, y).

    Returns:
        Optional[List[Tuple[int, int]]]: A list of (x, y) coordinates
            representing the shortest continuous path from start to end, or
            None if no valid path exists.
    """
    queue: deque[Tuple[int, int]] = deque([start])
    visited = set([start])
    parent: Dict[Tuple[int, int], Optional[Tuple[int, int]]] = {start: None}

    moves = {
        Direction.N: (0, -1),
        Direction.S: (0, 1),
        Direction.E: (1, 0),
        Direction.W: (-1, 0)
    }

    while queue:
        current = queue.popleft()

        if current == end:
            return reconstruct_path(parent, end)

        cx, cy = current
        current_cell = maze.get_cell(cx, cy)

        if not current_cell:
            continue

        for direction, (dx, dy) in moves.items():
            if not current_cell.has_wall(direction):
                nx, ny = cx + dx, cy + dy
                neighbor = (nx, ny)

                if neighbor not in visited:
                    queue.append(neighbor)
                    visited.add(neighbor)
                    parent[neighbor] = current

    return None


def reconstruct_path(
    parent: Dict[Tuple[int, int], Optional[Tuple[int, int]]],
    end: Tuple[int, int]
) -> List[Tuple[int, int]]:
    """Reconstructs the final path by tracing back from destination to start.

    Iterates backwards through the `parent` dictionary, which maps each
    visited cell to the cell from which it was reached. The resulting list
    is then reversed to provide the correct start-to-end order.

    Args:
        parent (Dict[Tuple[int, int], Optional[Tuple[int, int]]]): A
            dictionary mapping each cell's coordinates to its predecessor's.
        end (Tuple[int, int]): Destination coordinates (x, y) to trace from.

    Returns:
        List[Tuple[int, int]]: The reconstructed path in chronological order
            from the starting cell to the exit.
    """
    path = []
    current: Optional[Tuple[int, int]] = end
    while current is not None:
        path.append(current)
        current = parent[current]
    return path[::-1]
