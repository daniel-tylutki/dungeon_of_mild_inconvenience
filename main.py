import pygame

#pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True

while running:
    #poll for events
    #pygame.QUIT event means the user clicked X to close the window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill((0, 200, 0))

    #game render
    #flip() the display to show what is on the screen
    pygame.display.flip()

    #limits fps to 60
    clock.tick(60)

pygame.quit()