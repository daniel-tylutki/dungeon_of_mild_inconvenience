import pygame
import random

class Goblin:
    def __init__(self):
        self.x = random.randint(0, 1280)
        self.y = random.randint(0, 720)
        self.color = (0, 0, 0) #black

    def update(self):
        # AI can be added later
        pass

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, (self.x, self.y, 40, 40))