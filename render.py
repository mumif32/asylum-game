import pygame
from map_data import MAP, TILE, EXIT_POS
from settings import WIDTH, HEIGHT

COLOR_WALL = (32, 35, 42)
COLOR_WALL_EDGE = (18, 20, 24)
COLOR_FLOOR = (10, 11, 14)
COLOR_DOOR = (70, 45, 35)
COLOR_EXIT = (35, 95, 65)
COLOR_KEY = (190, 160, 40)
COLOR_PLAYER = (180, 190, 200)
COLOR_ENEMY = (150, 30, 30)
COLOR_HUD = (150, 150, 160)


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
                pygame.draw.rect(screen, COLOR_WALL_EDGE, (x, y, TILE, TILE), 1)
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
    overlay.fill((0, 0, 0, 210))
    screen.blit(overlay, (0, 0))

    font_big = pygame.font.SysFont(None, 64)
    font_small = pygame.font.SysFont(None, 32)

    t1 = font_big.render(title, True, (215, 215, 220))
    t2 = font_small.render(subtitle, True, (150, 150, 160))

    screen.blit(t1, (screen.get_width() // 2 - t1.get_width() // 2,
                     screen.get_height() // 2 - 50))
    screen.blit(t2, (screen.get_width() // 2 - t2.get_width() // 2,
                     screen.get_height() // 2 + 20))
    

def draw_button(screen, text, center, size=(260, 56)):
    rect = pygame.Rect(0, 0, size[0], size[1])
    rect.center = center

    mouse = pygame.mouse.get_pos()
    hovered = rect.collidepoint(mouse)

    bg = (60, 65, 95) if hovered else (28, 30, 42)
    border = (150, 155, 190) if hovered else (70, 75, 95)

    pygame.draw.rect(screen, bg, rect, border_radius=10)
    pygame.draw.rect(screen, border, rect, 2, border_radius=10)

    font = pygame.font.SysFont(None, 34)
    t = font.render(text, True, (200, 200, 210))
    screen.blit(t, (rect.centerx - t.get_width() // 2,
                    rect.centery - t.get_height() // 2))
    return rect


def draw_menu(screen):
    screen.fill((8, 8, 14))

    font_title = pygame.font.SysFont(None, 72)
    font_sub = pygame.font.SysFont(None, 28)

    title = font_title.render("ПОБЕГ ИЗ ПАЛАТЫ", True, (190, 190, 205))
    screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 140))

    sub = font_sub.render("Собери ключи и найди выход", True, (110, 110, 130))
    screen.blit(sub, (WIDTH // 2 - sub.get_width() // 2, 220))

    rect_play = draw_button(screen, "Играть", (WIDTH // 2, HEIGHT // 2))
    rect_quit = draw_button(screen, "Выйти", (WIDTH // 2, HEIGHT // 2 + 80))

    return rect_play, rect_quit


def draw_darkness(screen, player, camera, radius=240):
    """Ограничивает видимость кругом вокруг игрока + мерцание."""
    w, h = screen.get_size()
    cx = int(player.x - camera[0])
    cy = int(player.y - camera[1])

    radius = radius + random.randint(-8, 8)

    dark = pygame.Surface((w, h), pygame. SRCALPHA)
    dark.full((0, 0, 0, 225))
    pygame.draw.circle(dark, (0, 0, 0, 0), (cx, cy), radius)

    for i in range(3):
        r = radius + 10 + i * 14
        alpha = 70 - i * 20
        pygame.draw.circle(dark, (0, 0, 0, alpha), (cx, cy), r, width=14)

        screen.blit(dark, (0, 0))


def draw_vignette(screen):
    """Затемнение по краям экрана."""
    w, h = screen.get_size()
    overlay = pygame.Surface((w, h), pygame.SRCALPHA)
    overlay.full((0, 0, 0, 0))
    steps = 10
    for i in range(steps):
        alpha = int(130 * (i / steps) ** 1.4)
        margin = int((steps - i) * 14)
        pygame.draw.rect(overlay, (0, 0, 0, alpha), (margin, margin, w - margin * 2, h - margin * 2), width=28)
        screen.blit(overlay, (0, 0))
