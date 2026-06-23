import pygame

class Player:
    def __init__(self):
        self.x = 100
        self.y = 100
        self.color = (255, 255, 255) #white

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_s]:
            self.x -= 3
        if keys[pygame.K_w]:
            self.x += 3
        if keys[pygame.K_a]:
            self.y -= 3
        if keys[pygame.K_d]:
            self.y += 3
    
    def draw(self, screen):
        pygame.draw.circle(screen, self.color, (self.x, self.y), 20)