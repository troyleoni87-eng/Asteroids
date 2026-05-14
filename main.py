
import pygame # type: ignore
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player
from shot import Shot
from bomb import Bomb
from explosion import Projectile
from asteroid import Asteroid
from asteroidfield import AsteroidField
from logger import log_event
import sys

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    clock = pygame.time.Clock()
    dt = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)

    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    bombs = pygame.sprite.Group()
    bomb_frags = pygame.sprite.Group()

    AsteroidField.containers = (updatable)
    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    Bomb.containers = (bombs, updatable, drawable)
    Projectile.containers = (bomb_frags, updatable, drawable)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    asteroidfield = AsteroidField()

    while True:
        updatable.update(dt)
        dt = clock.tick(60) / 1000

        for asteroid in asteroids:
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        for asteroid in asteroids:
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()
        for asteroid in asteroids:
            for bomb in bombs:
                if bomb.collides_with(asteroid):
                    log_event("bomb_destroyed")
                    bomb.kill()
            
        for asteroid in asteroids:
            for frag in bomb_frags:
                if frag.collides_with(asteroid):
                    log_event("asteroid_exploded")
                    asteroid.split()
                    frag.kill()

        screen.fill("black")

        for drawing in drawable:
            drawing.draw(screen)


        pygame.display.flip()
        log_state()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                print("game quitter loser")
                return

if __name__ == "__main__":
    main()
