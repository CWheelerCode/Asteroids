# uv run main.py - Always needed as it doesn't work with vs code run option.
# Tests are case sensitive on normal strings which is stupid
# Ctrl+C to kill a program 
# For Testing leaving it running longer, the log needs to populate enough to pass the test...

import pygame
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state
from player import Player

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

    # Initialize the player
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)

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
        player.draw(screen)
        player.update(dt)





        #Update the display
        pygame.display.flip()
if __name__ == "__main__":
    main()
