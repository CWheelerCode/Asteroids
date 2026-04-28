# uv run main.py - Always needed as it doesn't work with vs code run option.
# Tests are case sensitive on normal strings which is stupid
# Ctrl+C to kill a program 

import pygame
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    # Initialize Pygame
    pygame.init()
    # Screen Setup
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Main game loop
    while True:
        log_state()
        for event in pygame.event.get():
            # Exit Loop - So Closing actually works
            if event.type == pygame.QUIT:
                return
        # Fills the screen background RGB
        screen.fill((0,0,0))


        #Update the display
        pygame.display.flip()

if __name__ == "__main__":
    main()
