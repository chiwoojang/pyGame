import sys
import pygame
from pygame.locals import QUIT

pygame.init()
Surface = pygame.display.set_mode((400, 300))
pygame.display.set_caption('Hello, Pygame!')
FPSCLOCK = pygame.time.Clock()

def main():
    """Main function for the Pygame application."""
    sysfont = pygame.font.SysFont(None, 36)
    counter = 0
    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()
        counter += 1

        Surface.fill((0, 0, 0))
        count_image = sysfont.render(str(counter), True, (255, 255, 255))
        Surface.blit(count_image, (50, 50))
        pygame.display.update()
        FPSCLOCK.tick(10)  # Limit the frame rate to 60 FPS

if __name__ == '__main__':
    main()
