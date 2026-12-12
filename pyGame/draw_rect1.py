import sys
import pygame
from pygame.locals import QUIT,Rect

pygame.init()
Surface = pygame.display.set_mode((400, 300))
pygame.display.set_caption('Draw Rectangle!')
FPSCLOCK = pygame.time.Clock()

def main():
    """Main function for the Pygame application."""
    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()

        Surface.fill((0, 0, 0))

        #빨간색 직사각형 그리기 (채워서)
        pygame.draw.rect(Surface, (255, 0, 0), Rect(10, 20, 100, 50))

        #빨간색 직사각형 굵기 3
        pygame.draw.rect(Surface, (255, 0, 0), Rect(10, 100, 50, 30), 3)

        #녹색 직사각형
        pygame.draw.rect(Surface, (0, 255, 0), Rect((100, 100), (50, 30)))

        #파란색 직사각형 Rect 객체 
        Rect1 = Rect(200, 100, 50, 30)
        pygame.draw.rect(Surface, (0, 0, 255), Rect1)

        pygame.display.update()
        FPSCLOCK.tick(3)  # Limit the frame rate to 60 FPS

if __name__ == '__main__':
    main()

