import pygame
from settings import WIDTH, HEIGHT, FPS, REQUIRED_KEYS
from map_data import MAP, ROOMS, ENEMY_PATH, EXIT_POS, PLAYER_START, TILE
from player import Player
from enemy import Enemy
from items import spawn_keys
import render
import audio


def reset_game():
    player = Player(*PLAYER_START)
    enemy = Enemy(*ENEMY_PATH[0])
    keys_list = spawn_keys(REQUIRED_KEYS, ROOMS)
    return player, enemy, keys_list, "PLAYING"


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Побег из палаты")
    clock = pygame.time.Clock()

    audio.init_audio()
    audio.play_music("assets/music.wav")

    player, enemy, keys_list, state = reset_game()
    state = "MENU"
    running = True

    while running:
        dt = clock.tick(FPS) / 1000

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if state == "MENU":
                    rect_play, rect_quit = render.draw_menu(screen)
                    if rect_play.collidepoint(event.pos):
                        player, enemy, keys_list, state = reset_game()
                    elif rect_quit.collidepoint(event.pos):
                        running = False
                
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r and state in ("GAME_OVER", "WIN"):
                    player, enemy, keys_list, state = reset_game()
                elif event.key == pygame.K_ESCAPE:
                    if state in ("PLAYING", "GAME_OVER", "WIN"):
                        state = "MENU"
                    else:
                        running = False
                    
        if state == "MENU":
            render.draw_menu(screen)
            pygame.display.flip()
            continue

        if state == "PLAYING":
            keys = pygame.key.get_pressed()
            player.update(keys, dt)
            enemy.update(dt, player)
            for k in keys_list:
                k.update(player)

            if enemy.touches(player):
                state = "GAME_OVER"

            all_collected = all(k.collected for k in keys_list)
            if all_collected and player.at_exit(EXIT_POS):
                state = "WIN"

        cam_x = player.x - WIDTH // 2
        cam_y = player.y - HEIGHT // 2
        map_w = len(MAP[0]) * TILE
        map_h = len(MAP) * TILE
        cam_x = max(0, min(cam_x, map_w - WIDTH))
        cam_y = max(0, min(cam_y, map_h - HEIGHT))
        camera = (cam_x, cam_y)

        screen.fill((0, 0, 0))
        render.draw_map(screen, camera)
        render.draw_keys(screen, keys_list, camera)
        render.draw_enemy(screen, enemy, camera)
        render.draw_player(screen, player, camera)

        render.draw_darkness(screen, player, camera)

        collected = sum(1 for k in keys_list if k.collected)
        render.draw_hud(screen, collected, len(keys_list))

        render.draw_vignette(screen)

        if state == "GAME_OVER":
            render.draw_overlay(screen, "Тебя могнули :(", "Нажми R для рестарта")
        elif state == "WIN":
            render.draw_overlay(screen, "Баронэсса Де Синяк Победа!", "Нажми R для рестарта")

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
