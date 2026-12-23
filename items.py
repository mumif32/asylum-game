import random
import math
from map_data import TILE, MAP
import audio

class Key:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.radius = 10
        self.collected = False

    def update(self, player):
        if not self.collected:
            if math.hypot(self.x - player.x, self.y - player.y) < self.radius + player.radius:
                self.collected = True
                audio.play_key()

def spawn_keys(n, rooms):
    keys = []
    used = set()
    attempts = 0
    while len(keys) < n and attempts < 500:
        attempts += 1
        x1, y1, x2, y2 = random.choice(rooms)
        tx = random.randint(x1 + 1, x2 - 1)   # +1/-1 — внутрь, без стен
        ty = random.randint(y1 + 1, y2 - 1)
        if not (0 <= ty < len(MAP) and 0 <= tx < len(MAP[0])):
            continue
        if MAP[ty][tx] != '.':
            continue
        if (tx, ty) in used:
            continue
        used.add((tx, ty))
        keys.append(Key(tx * TILE + TILE // 2, ty * TILE + TILE // 2))
    return keys
