# enemy.py
import math
from settings import ENEMY_SPEED, ENEMY_INTERVAL, ENEMY_RADIUS
from map_data import ENEMY_PATH, is_wall


class Enemy:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.radius = ENEMY_RADIUS
        self.speed = ENEMY_SPEED
        self.active = False
        self.timer = ENEMY_INTERVAL
        self.path_index = 0

    def update(self, dt, player):
        if not self.active:
            self.timer -= dt
            if self.timer <= 0:
                self.active = True
                self.path_index = 0
                self.x, self.y = ENEMY_PATH[0]
                self.timer = ENEMY_INTERVAL
            return

        target_x, target_y = ENEMY_PATH[self.path_index]
        dx = target_x - self.x
        dy = target_y - self.y
        dist = math.hypot(dx, dy)

        if dist < 5:
            self.path_index += 1
            if self.path_index >= len(ENEMY_PATH):
                self.active = False
                self.timer = ENEMY_INTERVAL
                self.path_index = 0
            return

        step = self.speed * dt
        nx = self.x + dx / dist * step
        ny = self.y + dy / dist * step

        if not is_wall(nx, ny):
            self.x = nx
            self.y = ny
        else:
            self.path_index += 1
            if self.path_index >= len(ENEMY_PATH):
                self.active = False
                self.timer = ENEMY_INTERVAL
                self.path_index = 0

    def touches(self, player):
        if not self.active:
            return False
        return math.hypot(self.x - player.x, self.y - player.y) < self.radius + player.radius
