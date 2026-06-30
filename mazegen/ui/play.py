"""Module for handling interactive gameplay within the terminal."""

import tty
import termios
import time
import sys

from mazegen.core.models import Maze, Direction
from mazegen.ui.render import print_maze, print_victory


def get_key() -> str:
    """Reads a single raw keypress from standard input.

    Temporarily modifies the terminal settings to read a single character
    (or an escape sequence) without requiring the user to press the Enter
    key. Safely restores the previous terminal settings afterward.

    Returns:
        str: The character or ANSI escape sequence (e.g., '\\x1b[A' for
            the Up arrow) representing the key pressed.
    """
    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)
    try:
        tty.setraw(sys.stdin.fileno())
        ch = sys.stdin.read(1)
        if ch == '\x1b':
            ch += sys.stdin.read(2)
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
    return ch


def play_game(maze: Maze, current_color: str) -> None:
    """Runs the interactive game mode for the provided maze.

    Initializes the player at the maze's entry point and enters a loop
    that continuously renders the maze, captures arrow key inputs, and
    updates the player's position if there are no blocking walls.
    Displays a victory screen and the total time taken upon finishing.

    Args:
        maze (Maze): The generated maze object to play on. Must have
            valid entry and exit coordinates initialized.
        current_color (str): The color styling used to render the
            walls of the maze in the terminal.

    Returns:
        None
    """
    if not maze.entry or not maze.exit:
        return

    px, py = maze.entry
    start_time = time.time()

    print("\033[2J\033[H", end="", flush=True)

    while True:
        print("\033[H", end="")
        print_maze(maze, wall_color=current_color, player_pos=(px, py))
        print(
            "\nUse ARROW KEYS to drive. Press 'q' to quit the game.",
            flush=True
        )

        if (px, py) == maze.exit:
            end_time = time.time()
            time_taken = end_time - start_time
            termios.tcsetattr(
                sys.stdin.fileno(),
                termios.TCSADRAIN,
                termios.tcgetattr(sys.stdin.fileno())
            )
            print_victory()
            print(f"\nYour time: \033[93m{time_taken:.2f} s!\033[0m")

            input("Press Enter to continue...")
            return

        key = get_key()

        if key == 'q':
            return

        current_cell = maze.get_cell(px, py)
        if not current_cell:
            continue

        if key == '\x1b[A' and not current_cell.has_wall(Direction.N):
            py -= 1
        elif key == '\x1b[B' and not current_cell.has_wall(Direction.S):
            py += 1
        elif key == '\x1b[C' and not current_cell.has_wall(Direction.E):
            px += 1
        elif key == '\x1b[D' and not current_cell.has_wall(Direction.W):
            px -= 1
