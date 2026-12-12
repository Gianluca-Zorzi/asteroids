import circleshape
import pygame
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
import random


class Asteroid(circleshape.CircleShape):
    def __ini(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self) -> None:
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        rand_angle = random.uniform(20, 50)
        split_velocity_1 = self.velocity.rotate(rand_angle)
        split_velocity_2 = self.velocity.rotate(-rand_angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        fragment_1 = Asteroid(self.position[0], self.position[1], new_radius)
        fragment_1.velocity = split_velocity_1 * 1.2
        fragment_2 = Asteroid(self.position[0], self.position[1], new_radius)
        fragment_2.velocity = split_velocity_2 * 1.2
