#!/usr/bin/env python3
"""Module for parsing input file."""


def parse_input_from_txt_file(input_filename: str) -> dict | None:
    """
    Processes the input file and validates its content and format.

    Args:
        input_filename: A name of the file to be processed.

    Returns:
        Dictionary with required data or None when any error raised.
        {
            width: int,
            height: int,
            entry: tuple(int, int),
            exit: tuple(int, int),
            output_file: str,
            perfect: bool
        }

    Raises:
        FileNotFoundError: If no given input file in the root directory.
        KeyError: If no proper key name in input file.
    """
    maze_data: dict = {}
    line_counter: int = 0
    try:
        with open(input_filename) as file:
            for line in file.readlines():
                line_counter += 1
                if line[0] == "#":
                    continue
                check_if_splitable(line, line_counter, input_filename)
                key, value = line.strip("\n").split("=")
                check_if_valid_key(key, input_filename)
                maze_data[key.lower()] = value

        check_if_file_has_txt_format(input_filename)
        check_if_file_has_txt_format(maze_data["output_file"])

        maze_data["width"] = int(maze_data["width"])
        maze_data["height"] = int(maze_data["height"])
        check_maze_size(maze_data["width"],
                        maze_data["height"], input_filename)

        entry_tuple = tuple(maze_data["entry"].split(","))
        maze_data["entry"] = tuple((int(entry_tuple[0]), int(entry_tuple[1])))
        check_if_entry_has_positive_values(maze_data["entry"], input_filename)

        exit_tuple = tuple(maze_data["exit"].split(","))
        maze_data["exit"] = tuple((int(exit_tuple[0]), int(exit_tuple[1])))
        check_if_exit_has_positive_values(maze_data["exit"], input_filename)

        check_entry_is_in_provided_maze(maze_data["width"],
                                        maze_data["height"],
                                        maze_data["entry"], input_filename)
        check_exit_is_in_provided_maze(maze_data["width"],
                                       maze_data["height"],
                                       maze_data["exit"], input_filename)

        check_if_entry_exit_is_not_inside_42_pattern(maze_data["width"],
                                                     maze_data["height"],
                                                     maze_data["entry"],
                                                     maze_data["exit"],
                                                     input_filename)

        check_if_perfect_is_true(maze_data["perfect"], input_filename)
        maze_data["perfect"] = bool(maze_data["perfect"])

        if "seed" in maze_data:
            maze_data["seed"] = int(maze_data["seed"])

    except FileNotFoundError:
        print(f"[[ ERROR ]] No such file: {input_filename} "
              + "Provide configuration file in the root directory.")
        exit()
    except KeyError:
        print("[[ ERROR ]] Wrong data. Valid format of the data looks like "
              + "example below: \n\tWIDTH=23 \n\tHEIGHT=20 \n\tENTRY=0,0 "
              + "\n\tEXIT=22,19 \n\tOUTPUT_FILE=output_maze.txt"
              + "\n\tPERFECT=True \nAll of these key=value pairs must "
              + "appear in the configuration file.")
        exit()
    except ValueError as err:
        print(err)
        exit()

    return maze_data


def check_if_splitable(line: str, line_nbr: int, filename: str) -> None:
    """
    Check if the text line from file contain '=' sign to split key and value.

    Args:
        line: Raw text line from the input file.
        line_nbr: Current line number inside input file.
        filename: Name of the input file.

    Raises:
        ValueError: If the line is not splittable by '=' sign.
    """
    if "=" not in line:
        raise ValueError(f"[[ ERROR ]] Invalid line with '{line[:-1]}'"
                         + f" in {filename} file (line: {line_nbr}). "
                         + "Valid format is exactly: 'KEY=VALUE'.")


def check_if_valid_key(key: str, filename: str) -> None:
    """
    Check if the input file contain only required keys.

    Args:
        key: Single key from input file.

    Raises:
        ValueError: If the key is not required for the program.
    """
    keys: tuple = "width", "height", "entry", \
                  "exit", "output_file", "perfect", "seed"
    if key.lower() not in keys:
        raise ValueError(f"[[ ERROR ]] Invalid key '{key}' in "
                         + f"{filename} file. \nValid data format "
                         + "looks like example below: \n\tWIDTH=23 "
                         + "\n\tHEIGHT=20 \n\tENTRY=0,0 \n\tEXIT=22,19 "
                         + "\n\tOUTPUT_FILE=output_maze.txt \n\tPERFECT=True "
                         + "\nAll of these KEY=VALUE pairs must appear "
                         + f"in your the configuration file ('{filename}'). "
                         + "\nAny additional data must be deleted "
                         + "from the file.")


def check_if_file_has_txt_format(filename: str) -> None:
    """
    Check if the file has .txt format.

    Args:
        filename: Name of the file.

    Raises:
        ValueImport: If file doesn't have .txt format.
    """
    if filename[-4:] != ".txt":
        raise ValueError("[[ ERROR ]] Wrong data format: "
                         + f"{filename}\n"
                         + "A .txt file format is required.")


def check_maze_size(width: int, height: int, filename: str) -> None:
    """
    Check if the maze is big enough to display '42' within.

    Args:
        width: Width of the maze.
        height: Height of the maze.
        filename: Name of the input file.

    Raises:
        ValueError: If maze is to small (width < 11 or height < 9).
        ValueError: If maze is to big (width > 23 or height > 20).
    """
    if width < 11 or height < 9:
        raise ValueError("[[ ERROR ]] Maze is to small to generate logo "
                         + f"'42'. \nCheck the data in the {filename} file. "
                         + "Provide bigger values. "
                         + "At least 11 for width and 9 for height.")
    if width > 23 or height > 20:
        raise ValueError("[[ ERROR ]] Provided width or height is not a "
                         + "reasonable size. \nCheck the data in the "
                         + f"{filename} file. Provide new values: "
                         + "no bigger than 23 for width and 20 for height.")


def check_if_entry_has_positive_values(entry_pos: tuple[int, ...],
                                       filename: str) -> None:
    """
    Check if the entry values has positive values.

    Args:
        entry_pos: Start position coordinates within the maze.
        filename: Name of the input file.

    Raises:
        ValueError: If any of two values is negative.
    """
    if entry_pos[0] < 0 or entry_pos[1] < 0:
        raise ValueError("[[ ERROR ]] Entry coordinates must be positive. "
                         + f"Check data in the {filename} file.")


def check_if_exit_has_positive_values(exit_pos: tuple[int, ...],
                                      filename: str) -> None:
    """
    Check if the exit values has positive values.

    Args:
        exit_pos: Exit position coordinates within the maze.
        filename: Name of the input file.

    Raises:
        ValueError: If any of two values is negative.
    """
    if exit_pos[0] < 0 or exit_pos[1] < 0:
        raise ValueError("[[ ERROR ]] Exit coordinates must be positive. "
                         + f"Check data in the {filename} file.")


def check_entry_is_in_provided_maze(width: int,
                                    height: int,
                                    entry_pos: tuple[int, ...],
                                    filename: str) -> None:
    """
    Check if the entry position fits with the given maze.

    Args:
        width: Width of the maze.
        height: Height of the maze.
        entry_pos: Pair of coordinates.
        filename: Name of the input file.

    Raises:
        ValueError: If entry coordinates are outside the maze.
    """
    if (entry_pos[0] > width - 1) or (entry_pos[1] > height - 1):
        raise ValueError("[[ ERROR ]] Entry position ('ENTRY') is "
                         + "outside the maze. Provide valid coordinates "
                         + f"into {filename} file.")


def check_exit_is_in_provided_maze(width: int,
                                   height: int,
                                   exit_pos: tuple[int, ...],
                                   filename: str) -> None:
    """
    Check if the exit position fits with the given maze.

    Args:
        width: Width of the maze.
        height: Height of the maze.
        exit_pos: Pair of coordinates.
        filename: Name of the input file.

    Raises:
        ValueError: If exit coordinates are outside the maze.
    """
    if (exit_pos[0] > width - 1) or (exit_pos[1] > height - 1):
        raise ValueError("[[ ERROR ]] Exit position ('EXIT') is "
                         + "outside the maze. Enter valid coordinates "
                         + f"into {filename} file.")


def check_if_entry_exit_is_not_inside_42_pattern(width: int,
                                                 height: int,
                                                 entry_pos: tuple[int, ...],
                                                 exit_pos: tuple[int, ...],
                                                 filename: str) -> None:
    """
    Check if the entry and exit positions are not in the '42' pattern.

    Args:
        width: Width of the maze.
        height: Height of the maze.
        entry_pos: Pair of the entry position coordinates.
        exit_pos: Pair of the exit position coordinates.
        filename: Name of the input file.

    Raises:
        ValueError: If entry position coordinates are in '42' pattern.
        ValueError: If exit position coordinates are in '42' pattern.
    """
    start_x = (width - 7) // 2
    start_y = (height - 5) // 2
    pattern = [
        (0, 0), (2, 0), (0, 1), (2, 1),
        (0, 2), (1, 2), (2, 2), (2, 3),
        (2, 4), (4, 0), (5, 0), (6, 0),
        (6, 1), (4, 2), (5, 2), (6, 2),
        (4, 3), (4, 4), (5, 4), (6, 4)
    ]
    for dx, dy in pattern:
        if entry_pos == (start_x + dx, start_y + dy):
            raise ValueError("[[ ERROR ]] Entry position ('ENTRY') is "
                             + "inside '42' pattern. \nProvide valid entry "
                             + f"position coordinates into {filename} file.")
        if exit_pos == (start_x + dx, start_y + dy):
            raise ValueError("[[ ERROR ]] Exit position ('EXIT') is "
                             + "inside '42' pattern. \nProvide valid exit "
                             + f"position coordinates into {filename} file.")


def check_if_perfect_is_true(is_perfect: str, filename: str) -> None:
    """
    Check if PERFECT has value True.

    Args:
        is_perfect: Value for the key 'perfect'.
        filename: Name of the input file.

    Raises:
        ValueError: If value PERFECT is not True.
    """
    if is_perfect.capitalize() != "True":
        raise ValueError("[[ ERROR ]] Invalid value for 'PERFECT' "
                         + f"('{is_perfect}') in {filename} file. "
                         + "\nFor actual version of *a-MAZE-ing* "
                         + "always must be 'True'. \n(Sorry, folks!)")
