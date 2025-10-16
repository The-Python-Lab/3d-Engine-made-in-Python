import pygame
from camera import Camera
from mesh import Mesh
from transform import rotate_x, rotate_y, rotate_z
import numpy as np
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
CLOCK = pygame.time.Clock()
FPS = 60

# Create a cube mesh
vertices = np.array([
    [-1, -1, -1],
    [ 1, -1, -1],
    [ 1,  1, -1],
    [-1,  1, -1],
    [-1, -1,  1],
    [ 1, -1,  1],
    [ 1,  1,  1],
    [-1,  1,  1]
], dtype=float)
edges = [
    (0,1), (1,2), (2,3), (3,0),
    (4,5), (5,6), (6,7), (7,4),
    (0,4), (1,5), (2,6), (3,7)
]
cube = Mesh(vertices, edges)
camera = Camera()

# angles
angle_x = 0.0
angle_y = 0.0
angle_z = 0.0

# movement
move_speed = 0.1
rotation_speed = 0.05

running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    # camera movement
    forward = camera.get_forward_vector()
    right = camera.get_right_vector()
    if keys[pygame.K_w]:
        camera.move(forward * move_speed)
    if keys[pygame.K_s]:
        camera.move(-forward * move_speed)
    if keys[pygame.K_a]:
        camera.move(right * move_speed)
    if keys[pygame.K_d]:
        camera.move(-right * move_speed)

    # camera rotation
    if keys[pygame.K_LEFT]:
        camera.rotate(-rotation_speed, 0)
    if keys[pygame.K_RIGHT]:
        camera.rotate(rotation_speed, 0)
    if keys[pygame.K_UP]:
        camera.rotate(0, rotation_speed)
    if keys[pygame.K_DOWN]:
        camera.rotate(0, -rotation_speed)

    screen.fill((30, 30, 30))

    rotated_vertices = rotate_x(cube.vertices, angle_x)
    rotated_vertices = rotate_y(rotated_vertices, angle_y)
    rotated_vertices = rotate_z(rotated_vertices, angle_z)

    projected_vertices = camera.project(rotated_vertices, SCREEN_WIDTH, SCREEN_HEIGHT)

    angle_x += 0.01
    angle_y += 0.01
    angle_z += 0.01

    # draw edges
    for edge in cube.edges:
        start = projected_vertices[edge[0]]
        end = projected_vertices[edge[1]]
        if start is None or end is None:
            continue
        pygame.draw.line(screen, (255, 255, 255), start[:2], end[:2], 2)


    pygame.display.flip()
    CLOCK.tick(FPS)

pygame.quit()


















