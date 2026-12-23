import sys
import os
import pygame

if getattr(sys, 'frozen', False):
  BASE = sys._MEIPASS
else:
  BASE = os.path.dirname(os.path.abspath(__file__))

key_sound = None

def init_audio():
  global key_sound
  try:
    pygame.mixer.init()
    key_sound = pygame.mixer.Sound(os.path.join(BASE, "assets", "key.wav"))
  except pygame.error:
    key_sound = None

def play_key():
  if key_sound:
    key_sound.play()

def play_music(path, loops =- 1):
  try:
    pygame.mixer.music.load(path)
    pygame.mixer.music.play(loops)
  except pygame.error:
    pass

def stop_music():
  try:
    pygame.mixer.music.stop()
  except pygame.error:
    pass
