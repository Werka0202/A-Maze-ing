#!/usr/bin/env python3
"""Main entry point for running the A-Maze-ing generator."""

import sys
import random

from mazegen.core.models import Maze
from mazegen.io.parser import parse_input_from_txt_file
from mazegen.io.exporter import update_output_file
from mazegen.ui.render import (
    print_maze,
    print_menu,
    print_available_colors,
    print_solution_screen
)
from mazegen.ui.play import play_game


def main() -> None:
    """Main execution function handling initialization and the game loop."""
    try:
        config_path = sys.argv[1] if len(sys.argv) > 1 else "config.txt"
        config_data = parse_input_from_txt_file(config_path)
        if config_data is None:
            raise ValueError("Could not parse config data.")
        if "seed" in config_data:
            random.seed(config_data["seed"])

    except ValueError as e:
        print(f"[[ ERROR ]] {e}")
        sys.exit(1)

    state = {
        "width": int(config_data["width"]),
        "height": int(config_data["height"]),
        "current_color": "white",
        "entry": config_data["entry"],
        "exit": config_data["exit"],
        "output_file": config_data["output_file"],
        "maze": Maze(
            int(config_data["width"]),
            int(config_data["height"]),
            entry=config_data["entry"],
            exit_pos=config_data["exit"]
        )
    }

    state["maze"].generate()
    path = state["maze"].solve()
    update_output_file(state["output_file"], state["maze"], path)

    def do_play() -> None:
        """Execute the interactive play command."""
        play_game(state["maze"], state["current_color"])

    def do_regen() -> None:
        """Regenerate the maze and update the output file."""
        new_maze = Maze(
            state["width"], state["height"],
            entry=state["entry"], exit_pos=state["exit"]
        )
        new_maze.generate()
        state.update({"maze": new_maze})
        new_path = state["maze"].solve()
        update_output_file(state["output_file"], state["maze"], new_path)

    def do_color() -> None:
        """Change the current wall color in the state."""
        print_available_colors()
        new = input("Enter color name: ").strip().lower()
        if new:
            state.update({"current_color": new})

    def do_anim() -> None:
        """Animate maze generation and update the output file."""
        new_maze = Maze(
            state["width"], state["height"],
            entry=state["entry"], exit_pos=state["exit"]
        )

        def anim_callback(m: Maze) -> None:
            print_maze(m, wall_color=state["current_color"])

        new_maze.generate(animate_func=anim_callback)
        state.update({"maze": new_maze})
        new_path = state["maze"].solve()
        update_output_file(state["output_file"], state["maze"], new_path)

    def do_solve() -> None:
        """Display the solution path for the current maze."""
        current_path = state["maze"].solve()
        print_solution_screen(
            state["maze"], state["current_color"], current_path)
        input("\nPress Enter to return to menu...")

    commands = {
        'g': do_play,
        'r': do_regen,
        'c': do_color,
        'a': do_anim,
        'p': do_solve
    }

    while True:
        print_maze(state["maze"], wall_color=state["current_color"])
        print_menu(state["current_color"])

        choice = input("Your choice: ").strip().lower()

        if choice == 'q':
            break

        if choice in commands:
            commands[choice]()
        elif choice != "":
            print("\n\033[91mUnknown command!\033[0m")


if __name__ == "__main__":
    main()
