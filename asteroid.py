import circleshape
import pygame
from constants import LINE_WIDTH


class Asteroid(circleshape.CircleShape):
    def __ini(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(
            screen, "white", self.position, self.radius, LINE_WIDTH
        )

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt
