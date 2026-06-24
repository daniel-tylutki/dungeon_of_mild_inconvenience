import pygame
import random
from camera import Camera

class Goblin:
    def __init__(self):
        self.x = random.randint(0, 1280)
        self.y = random.randint(0, 720)
        self.color = (0, 0, 0) #black

    def update(self):
        # AI can be added later
        pass

    def draw(self, screen, camera):
        pygame.draw.rect(screen, self.color, (self.x - camera.x, self.y - camera.y, 40, 40))


if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    import main

    main.main()
