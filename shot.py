from circleshape import CircleShape
from constants import LINE_WIDTH, SHOT_RADIUS
import pygame

class Shot(CircleShape):
    containers = ()
    def __init__(self, x, y, velocity=None):
        super().__init__(x, y, SHOT_RADIUS)
        self.velocity = velocity if velocity is not None else pygame.Vector2(0, 0)

    def draw(self, surface):
        pygame.draw.circle(
            surface,
            "white",
            self.position,
            self.radius,
            LINE_WIDTH
        )

    def update(self, dt):
        self.position += self.velocity * dt