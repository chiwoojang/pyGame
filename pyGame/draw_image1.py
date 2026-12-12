import sys
import pygame
from pygame.locals import QUIT

pygame.init()
Surface = pygame.display.set_mode((400, 300))
pygame.display.set_caption('Draw Image!')
FPSCLOCK = pygame.time.Clock()

def main():
    """Main function for the Pygame application."""
    # Load an image from file
    image = pygame.image.load('./images/sample1.png')  # Replace with your image path

    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()

        Surface.fill((255, 255, 255))  # Fill the surface with white color

        # Draw the image onto the surface
        Surface.blit(image, (50, 50))  # Draw the image at position (50, 50)

        pygame.display.update()
        FPSCLOCK.tick(60)  # Limit the frame rate to 60 FPS

if __name__ == '__main__':
    main()