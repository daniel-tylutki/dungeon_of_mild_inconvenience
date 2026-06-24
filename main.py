import pygame
from entities.player import Player
from entities.enemy import Goblin
from world import draw_world
from camera import Camera

def main():
    # pygame setup
    pygame.init()
    world_width = 3000
    world_height = 3000
    screen = pygame.display.set_mode((1280, 720))
    clock = pygame.time.Clock()
    camera = Camera(1280, 720, world_width, world_height)
    running = True

    # game objects
    player = Player()
    goblin = Goblin()

    while running:
        # poll for events
        # pygame.QUIT event means the user clicked X to close the window
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # update game objects
        player.update()
        goblin.update()
        camera.update(player)

        draw_world(screen, camera)
        player.draw(screen, camera)
        goblin.draw(screen, camera)

        # game render
        # flip() the display to show what is on the screen
        pygame.display.flip()

        # limits fps to 60
        clock.tick(60)


if __name__ == "__main__":
    main()