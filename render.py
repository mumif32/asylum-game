import pygame
from map_data import MAP, TILE, EXIT_POS
from settings import WIDTH, HEIGHT

COLOR_WALL = (85, 85, 95)
COLOR_FLOOR = (28, 28, 32)
COLOR_DOOR = (120, 90, 60)
COLOR_EXIT = (60, 180, 90)
COLOR_KEY = (255, 215, 0)
COLOR_PLAYER = (235, 235, 235)
COLOR_ENEMY = (220, 60, 60)
COLOR_HUD = (230, 230, 230)

def draw_map(screen, camera):
    cam_x, cam_y = camera
    for ty, row in enumerate(MAP):
        for tx, ch in enumerate(row):
            x = tx * TILE - cam_x
            y = ty * TILE - cam_y
            if x < -TILE or x > screen.get_width() or y < -TILE or y > screen.get_height():
                continue
            if ch == "#":
                pygame.draw.rect(screen, COLOR_WALL, (x, y, TILE, TILE))
                pygame.draw.rect(screen, (60, 60, 68), (x, y, TILE, TILE), 1)
            else:
                pygame.draw.rect(screen, COLOR_FLOOR, (x, y, TILE, TILE))
                if ch == "D":
                    pygame.draw.rect(screen, COLOR_DOOR, (x + 4, y + 4, TILE - 8, TILE - 8))

                    ex = EXIT_POS[0] - cam_x
                    ey = EXIT_POS[1] - cam_y
                    pygame.draw.rect(screen, COLOR_EXIT, (ex, ey, TILE, TILE))

def draw_player(screen, player, camera):
    cx = int(player.x - camera[0])
    cy = int(player.y - camera[1])
    pygame.draw.circle(screen, COLOR_PLAYER, (cx, cy), player.radius)

def draw_enemy(screen, enemy, camera):
    if not enemy.active:
        return
    cx = int(enemy.x - camera[0])
    cy = int(enemy.y - camera[1])
    pygame.draw.circle(screen, COLOR_ENEMY, (cx, cy), enemy.radius)

def draw_keys(screen, keys_list, camera):
    for k in keys_list:
        if not k.collected:
            cx = int(k.x - camera[0])
            cy = int(k.y - camera[1])
            pygame.draw.circle(screen, COLOR_KEY, (cx, cy), k.radius)

def draw_hud(screen, keys_collected, total):
    font = pygame.font.SysFont(None, 28)
    text = font.render(f"Ключи: {keys_collected}/{total}", True, COLOR_HUD)
    screen.blit(text, (16, 12))

def draw_overlay(screen, title, subtitle):
    overlay = pygame.Surface((screen.get_width(), screen.get_height()), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 170))
    screen.blit(overlay, (0, 0))

    font_big = pygame.font.SysFont(None, 64)
    font_small = pygame.font.SysFont(None, 32)

    t1 = font_big.render(title, True, (255, 255, 255))
    t2 = font_small.render(subtitle, True, (220, 220, 220))

    screen.blit(t1, (screen.get_width() // 2 - t1.get_width() // 2,
                     screen.get_height() // 2 - 50))
    screen.blit(t2, (screen.get_width() // 2 - t2.get_width() // 2,
                     screen.get_height() // 2 + 20))

def draw_button(screen, text, center, size=(260, 56)):
    rect = pygame.Rect(0, 0, size[0], size[1])
    rect.center = center

    mouse = pygame.mouse.get_pos()
    hovered = rect.collidepoint(mouse)

    bg = (90, 90, 130) if hovered else (50, 50, 75)
    border = (200, 200, 240) if hovered else (120, 120, 150)

    pygame.draw.rect(screen, bg, rect, border_radius=10)
    pygame.draw.rect(screen, border, rect, 2, border_radius=10)

    font = pygame.font.SysFont(None, 34)
    t = font.render(text, True, (240, 240, 240))
    screen.blit(t, (rect.centerx - t.get_width() // 2,
                    rect.centery - t.get_height() // 2))
    return rect

def draw_menu(screen):
    screen.fill((10, 10, 18))

    font_title = pygame.font.SysFont(None, 72)
    font_sub = pygame.font.SysFont(None, 28)

    title = font_title.render("ПОБЕГ ИЗ ПАЛАТЫ", True, (230, 230, 240))
    screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 140))

    sub = font_sub.render("Собери ключи и найди выход", True, (150, 150, 170))
    screen.blit(sub, (WIDTH // 2 - sub.get_width() // 2, 220))

    rect_play = draw_button(screen, "Играть", (WIDTH // 2, HEIGHT // 2))
    rect_quit = draw_button(screen, "Выйти", (WIDTH // 2, HEIGHT // 2 + 80))

    return rect_play, rect_quit
