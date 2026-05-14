import pygame
from constants import BOMB_RADIUS, LINE_WIDTH, BOMB_PROJECTILE_COUNT, BOMB_DETONATE_TIMER, BOMB_PROJECTILE_SPEED
from circleshape import CircleShape
from logger import log_event
from explosion import Projectile
import random

class Bomb(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, BOMB_RADIUS)
        self.timer = BOMB_DETONATE_TIMER

    def update(self, dt):
        self.timer -= dt
        self.position += self.velocity * dt
        if self.timer <= 0:
            self.explode()
    
    def draw(self, screen):
        pygame.draw.circle(screen, "blue", ((self.position.x), (self.position.y)), self.radius, LINE_WIDTH)

    def explode(self):
        self.kill()
        log_event("bomb exploded")
        angle = 0
        angle_step = 360 / BOMB_PROJECTILE_COUNT
        for i in range(BOMB_PROJECTILE_COUNT):
            angle += angle_step
            spawn_direction = pygame.Vector2(0, 1)
            vector_a = spawn_direction.rotate(angle)
            proj_1 = Projectile(self.position.x, self.position.y, BOMB_RADIUS / 2)
            proj_1.velocity = vector_a * BOMB_PROJECTILE_SPEED