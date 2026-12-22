import pygame
from settings import WIDTH, HEIGHT, FPS, ENEMY_INTERVAL, REQUIRED_KEYS
from map_data import MAP, ROOMS, ENEMY_PATH
from player import Player
from enemy import Enemy
from items import spawn_keys
import render
import audio

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock
audio.init_audio()

player = Player (100, 100)
enemy = Enemy(*ENEMY_PATH[0])
keys_list = spawn_keys(REQUIRED_KEYS, ROOMS)
state = "PLAYING"

def reset_game():
  global player, enemy, leys_list, state
  player = Player(100, 100)
  enemy = Enemy(*ENEMY_PATH[0])
  keys_list = spawn_keys(REQUIRED_KEYS, ROOMS)
  state = "PLAYING"

running = True
while running:
  dt = clock.tick(FPS) / 1000
  
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False
      
  if state == "PLAYING":
    keys = pygame.key.get_pressed()
    player.update(keys, dt)
    enemy.update(dt, player)
    for k in keys_list:
      k.update(player)
      
    if enemy.touches(player):
      state = "GAME_OVER"
  elif state in ("GAME_OVER", "WIN"):
    if pygame.key.get_pressed()[pygame.K_r]:
      reset_game()
      
  screen.fill((0, 0, 0))
  render.draw_map(screen, (0, 0))
  render.draw_player(screen, player, (0, 0))
  render.draw_enemy(screen, enemy, (0, 0))
  render.draw_hud(screen, 0, REQUIRED_KEYS)
  pygame.display.flip()

pygame.quit()
