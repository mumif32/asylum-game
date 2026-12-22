import pygame

def init_audio():
  try:
    pygame.mixer.init()
  except pygame.error:
    pass

def play_musiv(path, loops =- 1):
  try:
    pygame.mixer,music,load(path)
    pygame.mixer.music.play(loops)
  except pygame.error:
    pass

def stop_music():
  try:
    pygame.mixer.music.stop()
  except pygame.error:
    pass
