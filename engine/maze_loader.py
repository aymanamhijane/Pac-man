from mazegenerator import MazeGenerator
from engine.maze import Maze
from engine.errors import MazeError


def generate_maze(width: int, height: int, seed: int) -> Maze:
    """Generate a Pac-Man maze with the assigned maze package.

    The entry is the top-left corner and the exit is the bottom-right
    corner. The maze is not perfect, so it has loops.

    Args:
        width: Number of columns.
        height: Number of rows.
        seed: Seed for the generator. 0 means a random maze.

    Returns:
        The generated maze.

    Raises:
        MazeError: If the maze package fails or gives an invalid grid.
    """

    try:
        generator = MazeGenerator(
            size=(width, height),
            perfect=False,
            entry_cell=(0, 0),
            exit_cell=(width - 1, height - 1),
            seed=seed,
        )
        maze_grid = generator.maze
        return Maze(grid=maze_grid)
    except Exception as error:
        raise MazeError(
            f"Cannot generate a {width}x{height} maze (seed {seed}): "
            "list index out of range"
        ) from error
