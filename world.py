import pygame
from camera import Camera
def draw_world(screen, camera):
    #draw simple world elements
    pygame.draw.rect(screen, (34, 139, 34), (0-camera.x, 0-camera.y, 3000, 3000)) #green background


if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[0]))
    import main

    main.main()
