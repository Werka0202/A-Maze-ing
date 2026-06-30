"""Module for visually rendering the maze and UI in the terminal."""

from typing import Optional, Tuple, List, Set
import colorsys
import time

from mazegen.core.models import Maze, Direction


WALL_STYLE = "██"
ENTRY_MARKER = "🚦"
EXIT_MARKER = "🏁"
PLAYER_MARKER = "🚘"
SOLUTION_MARKER = "▒▒"

COLORS = {
    "solution": "\033[91m",
    "yellow": "\033[93m",
    "green": "\033[92m",
    "cyan": "\033[96m",
    "blue": "\033[94m",
    "magenta": "\033[95m",
    "white": "\033[97m",
    "reset": "\033[0m"
}


def print_maze(
    maze: Maze,
    wall_color: str = "white",
    player_pos: Optional[Tuple[int, int]] = None,
    solution_path: Optional[List[Tuple[int, int]]] = None
) -> None:
    """Prints the maze to standard output using ANSI escape codes.

    Translates the logical grid of the maze into a visual representation
    in the terminal. Handles rendering of walls, player position, entry
    and exit markers, and an optional solution path.

    Args:
        maze (Maze): The generated maze object to render.
        wall_color (str, optional): The color style for the walls. Can be
            a standard color name, 'rainbow', or 'holo'. Defaults to "white".
        player_pos (Optional[Tuple[int, int]], optional): Coordinates
            (x, y) of the player to draw a marker. Defaults to None.
        solution_path (Optional[List[Tuple[int, int]]], optional): A list
            of coordinates representing the shortest path. Defaults to None.

    Returns:
        None
    """
    reset = COLORS["reset"]
    sol_color = COLORS["solution"]

    def get_color(x: int) -> str:
        if wall_color not in ["rainbow", "holo"]:
            return COLORS.get(wall_color, COLORS["white"])

        ratio = x / max(1, maze.width - 1)

        if wall_color == "rainbow":
            hue = ratio * 0.7
            saturation = 0.5
        else:
            hue = 0.5 + ratio * 0.4
            saturation = 0.4

        rgb_normalized = colorsys.hsv_to_rgb(hue, saturation, 1.0)
        red, green, blue = [int(val * 255) for val in rgb_normalized]

        return f"\033[38;2;{red};{green};{blue}m"

    render_w = maze.width * 2 + 1
    render_h = maze.height * 2 + 1
    render_grid = [[True for _ in range(render_w)] for _ in range(render_h)]
    marker_grid = [["" for _ in range(render_w)] for _ in range(render_h)]

    sol_set: Set[Tuple[int, int]] = (
        set(solution_path) if solution_path else set()
    )

    for y in range(maze.height):
        for x in range(maze.width):
            cell = maze.get_cell(x, y)
            if not cell:
                continue

            if not cell.is_42:
                render_grid[y * 2 + 1][x * 2 + 1] = False

                if player_pos and player_pos == (x, y):
                    marker_grid[y * 2 + 1][x * 2 + 1] = PLAYER_MARKER
                elif hasattr(maze, 'entry') and maze.entry == (x, y):
                    marker_grid[y * 2 + 1][x * 2 + 1] = ENTRY_MARKER
                elif hasattr(maze, 'exit') and maze.exit == (x, y):
                    marker_grid[y * 2 + 1][x * 2 + 1] = EXIT_MARKER
                elif (x, y) in sol_set:
                    if not marker_grid[y * 2 + 1][x * 2 + 1]:
                        marker_grid[y * 2 + 1][x * 2 + 1] = (
                            sol_color + SOLUTION_MARKER + reset
                        )

            if not cell.has_wall(Direction.E):
                render_grid[y * 2 + 1][x * 2 + 2] = False
            if not cell.has_wall(Direction.S):
                render_grid[y * 2 + 2][x * 2 + 1] = False

    if solution_path:
        for i in range(len(solution_path)):
            x, y = solution_path[i]
            ry, rx = y * 2 + 1, x * 2 + 1
            if not marker_grid[ry][rx]:
                marker_grid[ry][rx] = sol_color + SOLUTION_MARKER + reset
            if i < len(solution_path) - 1:
                next_x, next_y = solution_path[i + 1]
                mid_y = y + next_y + 1
                mid_x = x + next_x + 1
                marker_grid[mid_y][mid_x] = sol_color + SOLUTION_MARKER + reset

    full_output = []
    for y in range(render_h):
        row_str = ""
        for x in range(render_w):
            if render_grid[y][x]:
                row_str += get_color(x // 2) + WALL_STYLE + reset
            else:
                if marker_grid[y][x]:
                    row_str += marker_grid[y][x]
                else:
                    row_str += "  "
        full_output.append(row_str)

    print("\n".join(full_output))


def print_victory() -> None:
    """Displays a victory animation and an ASCII trophy cup.

    Uses ANSI escape codes to clear the screen and create a blinking
    effect to celebrate the player reaching the exit.

    Returns:
        None
    """
    cup_ascii = [
        "           \033[93m___________\033[0m",
        "          \033[93m'._==_==_=_.'\033[0m",
        "          \033[93m.-\\:      /-.\033[0m",
        "         \033[93m| (|:.     |) |\033[0m",
        "          \033[93m'-|:.     |-'\033[0m",
        "            \033[93m\\::.    /\033[0m",
        "             \033[93m'::. .'\033[0m",
        "               \033[93m) (\033[0m",
        "             \033[93m_.' '._\033[0m",
        "            \033[93m`\"\"\"\"\"\"\"`\033[0m"
    ]

    for _ in range(3):
        print("\033[2J\033[H", end="", flush=True)
        print("\n\n")
        for line in cup_ascii:
            print(line)
        print("\n      \033[1;92m🏁 YOU REACHED THE FINISH LINE! 🏁\033[0m")
        time.sleep(0.4)
        print("\033[2J\033[H", end="", flush=True)
        time.sleep(0.2)

    print("\n\n")
    for line in cup_ascii:
        print(line)
    print("\n      \033[1;92m🏁 YOU REACHED THE FINISH LINE! 🏁\033[0m\n")


def print_menu(current_color: str) -> None:
    """Prints the main interactive menu options to the terminal.

    Args:
        current_color (str): The currently active wall color to display.

    Returns:
        None
    """
    print(f"\nCurrent color: {current_color.upper()}")
    print("[g] - PLAY! (arrow keys)")
    print("[a] - ANIMATE maze generation")
    print("[r] - Generate new maze")
    print("[c] - Change color")
    print("[p] - path / solution")
    print("[q] - Quit")


def print_available_colors() -> None:
    """Prints all available wall colors with their respective ANSI styling.

    Returns:
        None
    """
    holo_txt = (
        "\033[38;2;255;182;193mh\033[38;2;221;160;221mo"
        "\033[38;2;135;206;250ml\033[38;2;127;255;212mo\033[0m"
    )
    rainbow_txt = (
        "\033[91mr\033[93ma\033[92mi"
        "\033[96mn\033[94mb\033[95mo"
        "\033[91mw\033[0m"
    )
    yellow_txt = "\033[93myellow\033[0m"
    green_txt = "\033[92mgreen\033[0m"
    cyan_txt = "\033[96mcyan\033[0m"
    blue_txt = "\033[94mblue\033[0m"
    magenta_txt = "\033[95mmagenta\033[0m"
    white_txt = "\033[97mwhite\033[0m"

    print(
        f"\nAvailable colors: {holo_txt}, {rainbow_txt}, "
        f"{yellow_txt}, {green_txt}, {cyan_txt}, "
        f"{blue_txt}, {magenta_txt}, {white_txt}"
    )


def print_solution_screen(
    maze: Maze,
    current_color: str,
    path: List[Tuple[int, int]]
) -> None:
    """Clears the screen and prints the maze with the solution path.

    Args:
        maze (Maze): The maze object to render.
        current_color (str): The color styling used for the walls.
        path (List[Tuple[int, int]]): The list of (x, y) coordinates
            forming the shortest solution path.

    Returns:
        None
    """
    print("\033[2J\033[H", end="", flush=True)
    print("\n" + "=" * 40 + "\n")
    print_maze(maze, wall_color=current_color, solution_path=path)
    print(f"\n\033[92mShortest path found! Length: {len(path)} steps.\033[0m")
