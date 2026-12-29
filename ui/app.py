"""The App owns the window, the clock and the main loop."""

from pathlib import Path

import pygame

from engine.maze import Maze
from ui.renderers.maze_renderer import MazeRenderer

BASE_DIR = Path(__file__).resolve().parent.parent
ASSET_DIR = BASE_DIR / "assets" 

class App:
    """Window, main loop and current screen."""

    def __init__(self, config: dict, maze: Maze) -> None:
        pygame.init()
        self.config = config
        self.width, self.height = pygame.display.get_desktop_sizes()[0]
        self.screen = pygame.display.set_mode(
            (self.width, self.height),
            pygame.FULLSCREEN,
        )
        pygame.display.set_caption("Pac-Man Basketball")

        self.clock = pygame.time.Clock()
        self.running = True
        self.level_index = 0

        self.background_menu = self.load_image(
            "Midnight Arena Court with Open Center.png",
            size=(self.width, self.height),
            alpha=False,
        )
        self.maze = MazeRenderer(self.screen, maze)

    @staticmethod
    def load_image(
        filename: str,
        size: tuple[int, int] | None = None,
        alpha: bool = True,
    ) -> pygame.Surface:
        """Load an image from assets or its subfolders."""

        path = ASSET_DIR / filename

        if not path.is_file():
            matches = list(ASSET_DIR.rglob(filename))

            if not matches:
                raise FileNotFoundError(f"Missing asset: {filename}")

            if len(matches) > 1:
                raise ValueError(f"Multiple assets found: {filename}")

            path = matches[0]

        image = pygame.image.load(str(path))
        image = image.convert_alpha() if alpha else image.convert()

        if size is not None:
            image = pygame.transform.smoothscale(image, size)

        return image
    def handle_events(self) -> None:
        """Handle window and keyboard events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
            # self.field.player.handle_event(event)

    def _draw(self) -> None:
        """Draw one frame."""
        self.screen.blit(self.background_menu, (0, 0))

        self.maze.draw()

        # for pgm in self.field.pgms.values():
        #     pgm.draw()
        # for s_pgm in self.field.super_pgms.values():
        #     s_pgm.draw()

        # for ghost in self.field.ghosts:
        #     ghost.draw()

        # self.field.player.draw()

        pygame.display.flip()

    # def _update(self) -> None:
    #     """Update the game objects."""
    #     self.field.player.update()
    #     # self.field.update(self.config)      # <- NEW

    #     for ghost in self.field.ghosts:
    #         ghost.update()

    def run(self) -> None:
        """Main loop at 60 FPS."""
        while self.running:
            self.handle_events()

            if not self.running:
                break

            # self._update()
            self._draw()

            self.clock.tick(60)

if __name__ == "__main__":
    # Smallest preview with the 42 pattern (14 x 10, seed 42).
    preview = Maze([
        [9, 1, 1, 1, 1, 1, 1, 1, 5, 5, 5, 1, 1, 3],
        [10, 10, 8, 6, 8, 2, 12, 4, 5, 5, 3, 8, 4, 2],
        [8, 0, 2, 15, 10, 8, 3, 15, 15, 15, 10, 10, 9, 2],
        [10, 12, 2, 15, 12, 6, 8, 5, 7, 15, 10, 8, 6, 10],
        [12, 5, 2, 15, 15, 15, 10, 15, 15, 15, 10, 12, 3, 10],
        [9, 3, 8, 1, 3, 15, 10, 15, 13, 5, 0, 5, 6, 10],
        [8, 6, 8, 4, 2, 15, 10, 15, 15, 15, 8, 1, 3, 10],
        [8, 5, 6, 9, 4, 1, 2, 9, 5, 3, 8, 2, 10, 10],
        [10, 9, 3, 12, 3, 10, 8, 2, 9, 2, 10, 10, 10, 10],
        [12, 4, 4, 5, 6, 12, 6, 12, 4, 4, 4, 4, 4, 6],
    ])
    app = App(config={}, maze=preview)
    app.run()
