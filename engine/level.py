import random
from dataclasses import dataclass

from engine.geometry import Position
from engine.maze import Maze
from engine.maze_loader import generate_maze
from engine.pathfinding import reachable_cells


MAX_SEED: int = 2**31 - 1


@dataclass
class Level:
    """Everything that is placed in one level at its start.

    Attributes:
        maze: The maze of the level.
        player_start: The cell where the player starts and respawns.
        ghost_starts: The start cell of each ghost. The ghost number i
            starts at item i.
        pacgums: The cells that hold a pacgum.
        super_pacgums: The cells that hold a super-pacgum.
    """
    maze: Maze
    player_start: Position
    ghost_starts: list[Position]
    pacgums: set[Position]
    super_pacgums: set[Position]


def pick_seed(level_number: int, config_seed: int) -> int:
    """Return the seed to use for a level.

    Level 1 uses the seed from the config file, so it is the same
    maze in every game. Every other level uses a random seed. The
    random seed is never 0, because 0 means "random" in the maze
    package and the real seed would be unknown.

    Args:
        level_number: The number of the level. The first level is 1.
        config_seed: The seed from the config file.

    Returns:
        The seed for the maze and the pacgums of this level.
    """
    if level_number == 1:
        return config_seed
    return random.randint(1, MAX_SEED)


def find_player_start(maze: Maze) -> Position:
    """Return the cell where the player starts.

    The start is the reachable cell nearest to the centre of the maze.
    If the centre cell is open, it is the start. If two cells are at
    the same distance, the smallest y wins, then the smallest x.

    Args:
        maze: The maze of the level.

    Returns:
        The position of the player start.
    """

    centre: Position = Position(maze.width // 2, maze.height // 2)
    reachable: set[Position] = reachable_cells(maze, Position(0, 0))
    nearest = min(
        reachable,
        key=lambda cell: (
            abs(cell.x - centre.x) + abs(cell.y - centre.y),
            cell.y,
            cell.x,
        ),
    )
    return nearest


def find_pacgum_cells(
    maze: Maze, start: Position, max_count: int, seed: int
) -> set[Position]:
    """Return the cells that hold a pacgum (a small dot).

    Every reachable cell gets a pacgum, except the four corners
    (super-pacgums and ghosts) and the player start. If there are more
    cells than max_count, max_count cells are chosen at random. The same
    seed always gives the same cells.

    Args:
        maze: The maze of the level.
        start: The cell where the player starts.
        max_count: The maximum number of pacgums.
        seed: Seed of the random choice.

    Returns:
        The set of cells with a pacgum.
    """
    reachable: set[Position] = reachable_cells(maze, Position(0, 0))
    excluded: set[Position] = {start} | set(maze.corners)
    pacgum_cells: set[Position] = reachable - excluded
    if len(pacgum_cells) <= max_count:
        return pacgum_cells
    sorted_cells: list[Position] = sorted(
        pacgum_cells, key=lambda cell: (cell.y, cell.x)
    )
    random_gen = random.Random(seed)
    picked_cells: list[Position] = random_gen.sample(sorted_cells, k=max_count)
    return set(picked_cells)


def find_super_pacgum_cells(maze: Maze) -> set[Position]:
    """Return the cells that hold a super-pacgum.

    There is one super-pacgum in each corner of the maze.

    Args:
        maze: The maze of the level.

    Returns:
        The set of the four corner cells.
    """
    return set(maze.corners.copy())


def find_ghost_starts(maze: Maze) -> list[Position]:
    """Return the start cell of each ghost.

    There is one ghost in each corner. The order is the same as
    maze.corners: top-left, top-right, bottom-left, bottom-right.
    The ghost number i starts at item i of the list.

    Args:
        maze: The maze of the level.

    Returns:
        The list of the four corner cells.
    """
    return maze.corners.copy()


def build_level(width: int, height: int, seed: int, max_pacgums: int) -> Level:
    """Build a level: generate the maze and place everything in it.

    The same seed is used for the maze and for the choice of the
    pacgum cells, so the same arguments always give the same level.

    Args:
        width: Number of columns of the maze.
        height: Number of rows of the maze.
        seed: Seed for the maze and for the pacgum choice.
        max_pacgums: The maximum number of pacgums.

    Returns:
        The new level.

    Raises:
        MazeError: If the maze cannot be generated or is not usable.
    """
    maze: Maze = generate_maze(width, height, seed)
    start: Position = find_player_start(maze)
    level: Level = Level(
        maze,
        start,
        find_ghost_starts(maze),
        find_pacgum_cells(maze, start, max_pacgums, seed),
        find_super_pacgum_cells(maze),
    )
    return level
