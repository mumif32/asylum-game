import math
import pygame
from settings import PLAYER_SPEED, PLAYER_RADIUS
from map_data import is_wall

class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.speed = PLAYER_SPEED
        self.radius = PLAYER_RADIUS

    def update(self, keys, dt):
        dx = 0
        dy = 0
        if keys[pygame.K_a] or keys[pygame.K_LEFT]: 
            dx -= 1
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]: 
            dx += 1
        if keys[pygame.K_w] or keys[pygame.K_UP]: 
            dy -= 1
        if keys[pygame.K_s] or keys[pygame.K_DOWN]: 
            dy += 1


        length = math.hypot(dx, dy)
        if length > 0:
            dx /= length
            dy /= length
            self.try_move(dx * self.speed * dt, dy * self.speed * dt)

    def try_move(self, dx, dy):
        nx = self.x + dx
        if not is_wall(nx - self.radius, self.y) and not is_wall(nx + self.radius, self.y):
            self.x = nx

        ny = self.y + dy
        if not is_wall(self.x, ny - self.radius) and not is_wall(self.x, ny + self.radius):
            self.y = ny

    def at_exit(self, exit_pos):
        return math.hypot(self.x - exit_pos[0], self.y - exit_pos[1]) < self.radius + 24
