import pygame
from circleshape import CircleShape
from constants import BOMB_PROJECTILE_RADIUS, LINE_WIDTH
class Projectile(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, BOMB_PROJECTILE_RADIUS)

    def draw(self, screen):
        pygame.draw.circle(screen, "purple", ((self.position.x), (self.position.y)), self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += self.velocity * dt

    # GRoups, velocity and crap