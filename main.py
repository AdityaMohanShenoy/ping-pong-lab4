import pygame
from game.game_engine import GameEngine

pygame.init()
WIDTH, HEIGHT = 800, 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ping Pong - Pygame Version")
BLACK = (0, 0, 0)
FPS = 60

def main():
    clock = pygame.time.Clock()
    engine = GameEngine(WIDTH, HEIGHT)
    running = True
    while running:
        engine.handle_input()
        engine.update()
        SCREEN.fill(BLACK)
        engine.render(SCREEN)
        pygame.display.flip()
        clock.tick(FPS)

if __name__ == "__main__":
    main()
