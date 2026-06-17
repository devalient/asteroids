import pygame
import sys
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f'Screen width: {SCREEN_WIDTH}')
    print(f'Screen height: {SCREEN_HEIGHT}')
    pygame.init()
    screen: pygame.Surface = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Time variables
    clock: pygame.time.Clock = pygame.time.Clock()
    dt: float = 0.0

    # Pygame Groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids: Asteroid = pygame.sprite.Group()
    shots:Shot = pygame.sprite.Group()

    # Screen objects
    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    asteroid_field = AsteroidField()
    Shot.containers = (shots, updatable, drawable)

    # Main game loop
    while True:
        log_state()
        # Close the game when closing the window
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill('black')
        # Update the Delta Time tracker
        updatable.update(dt)
        # Collision detection
        for asteroid_obj in asteroids:
            # Asteroid - Player
            if asteroid_obj.collides_with(player):
                log_event('player_hit')
                print('Game Over')
                sys.exit()
            # Asteriod - Shots
            for shot_obj in shots:
                if asteroid_obj.collides_with(shot_obj):
                    log_event('asteroid_shot')
                    shot_obj.kill()
                    asteroid_obj.split()
        # Draw items to screen
        for drawabel_object in drawable:
            drawabel_object.draw(screen)
        player.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
