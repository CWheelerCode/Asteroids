# uv run main.py - Always needed as it doesn't work with vs code run option.
# Tests are case sensitive on normal strings which is stupid
# Ctrl+C to kill a program 
# For Testing leaving it running longer, the log needs to populate enough to pass the test...

import pygame
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
import sys

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    # Initialize Pygame
    pygame.init()
    fps = pygame.time.Clock()
    dt = 0

    # Screen Setup
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Initialize the player and creates groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    asteroids_field = AsteroidField()
    Shot.containers = (shots, drawable, updatable)

    # Main game loop
    while True:
        log_state()
        for event in pygame.event.get():
            # Exit Loop - So Closing actually works
            if event.type == pygame.QUIT:
                return


        dt = fps.tick(60) / 1000
        #print(dt)
        # Fills the screen background RGB
        screen.fill((0,0,0))
        # Loads the player
        updatable.update(dt)
        # Collision Detection - (Parameter should be who it collides with)
        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print ("Game over!")
                sys.exit()

        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()


        for object in drawable:
            object.draw(screen)





        #Update the display
        pygame.display.flip()
if __name__ == "__main__":
    main()
