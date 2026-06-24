import pygame
from camera import Camera

class Player:
    def __init__(self):
        self.x = 100
        self.y = 100
        self.color = (255, 255, 255) #white

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.y -= 3
        if keys[pygame.K_s]:
            self.y += 3
        if keys[pygame.K_a]:
            self.x -= 3
        if keys[pygame.K_d]:
            self.x += 3
    
    def draw(self, screen, camera):
        pygame.draw.circle(screen, self.color, (self.x - camera.x, self.y - camera.y), 20)


if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    import main

    main.main()
