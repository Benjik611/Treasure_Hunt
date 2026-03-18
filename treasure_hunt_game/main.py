import pygame
import sys
import os
from settings import *
from maze import levels
from player import Player
from enemy import Enemy
from powerup import FreezePowerUp

pygame.init()
pygame.mixer.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Treasure Hunt Maze")
clock = pygame.time.Clock()

font = pygame.font.SysFont(None, 30)
big_font = pygame.font.SysFont(None, 60)
medium_font = pygame.font.SysFont(None, 40)

wall_img = pygame.image.load(os.path.join("assets", "wall.png")).convert_alpha()
wall_img = pygame.transform.scale(wall_img, (TILE_SIZE, TILE_SIZE))

treasure_img = pygame.image.load(os.path.join("assets", "treasure.png")).convert_alpha()
treasure_img = pygame.transform.scale(treasure_img, (TILE_SIZE - 20, TILE_SIZE - 20))

exit_locked_img = pygame.image.load(os.path.join("assets", "exit_locked.png")).convert_alpha()
exit_locked_img = pygame.transform.scale(exit_locked_img, (TILE_SIZE, TILE_SIZE))

exit_open_img = pygame.image.load(os.path.join("assets", "exit_open.png")).convert_alpha()
exit_open_img = pygame.transform.scale(exit_open_img, (TILE_SIZE, TILE_SIZE))

collect_sound = pygame.mixer.Sound(os.path.join("assets", "collect.wav"))
hit_sound = pygame.mixer.Sound(os.path.join("assets", "hit.wav"))
win_sound = pygame.mixer.Sound(os.path.join("assets", "win.wav"))
powerup_sound = pygame.mixer.Sound(os.path.join("assets", "powerup.wav"))


def load_level(level_index):
    walls = []
    treasures = []
    powerups = []
    exit_rect = None
    player = None
    enemy = None

    maze_layout = levels[level_index]

    for row_index, row in enumerate(maze_layout):
        for col_index, tile in enumerate(row):
            x = col_index * TILE_SIZE
            y = row_index * TILE_SIZE

            if tile == "#":
                walls.append(pygame.Rect(x, y, TILE_SIZE, TILE_SIZE))
            elif tile == "P":
                player = Player(x, y)
            elif tile == "T":
                treasures.append(pygame.Rect(x + 10, y + 10, TILE_SIZE - 20, TILE_SIZE - 20))
            elif tile == "E":
                exit_rect = pygame.Rect(x, y, TILE_SIZE, TILE_SIZE)
            elif tile == "M":
                enemy = Enemy(x, y)
            elif tile == "F":
                powerups.append(FreezePowerUp(x, y))

    return player, enemy, walls, treasures, powerups, exit_rect


def reset_level(level_index):
    player, enemy, walls, treasures, powerups, exit_rect = load_level(level_index)
    score = 0
    total_treasures = len(treasures)
    exit_unlocked = False
    start_time = pygame.time.get_ticks()
    freeze_end_time = 0
    lives = PLAYER_LIVES
    hit_cooldown = 0
    return player, enemy, walls, treasures, powerups, exit_rect, score, total_treasures, exit_unlocked, start_time, freeze_end_time, lives, hit_cooldown


def draw_torch(screen, player_rect):
    darkness = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    darkness.fill((0, 0, 0, 220))
    pygame.draw.circle(darkness, (0, 0, 0, 0), player_rect.center, TORCH_RADIUS)
    screen.blit(darkness, (0, 0))


game_state = "start"
current_level = 0
max_levels = len(levels)

player = None
enemy = None
walls = []
treasures = []
powerups = []
exit_rect = None
score = 0
total_treasures = 0
exit_unlocked = False
start_time = 0
freeze_end_time = 0
lives = PLAYER_LIVES
hit_cooldown = 0

running = True
while running:
    clock.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if game_state == "start" and event.key == pygame.K_SPACE:
                current_level = 0
                player, enemy, walls, treasures, powerups, exit_rect, score, total_treasures, exit_unlocked, start_time, freeze_end_time, lives, hit_cooldown = reset_level(current_level)
                game_state = "playing"

            elif game_state == "game_over":
                if event.key == pygame.K_r:
                    player, enemy, walls, treasures, powerups, exit_rect, score, total_treasures, exit_unlocked, start_time, freeze_end_time, lives, hit_cooldown = reset_level(current_level)
                    game_state = "playing"
                elif event.key == pygame.K_q:
                    running = False

            elif game_state == "final_win":
                if event.key == pygame.K_r:
                    current_level = 0
                    player, enemy, walls, treasures, powerups, exit_rect, score, total_treasures, exit_unlocked, start_time, freeze_end_time, lives, hit_cooldown = reset_level(current_level)
                    game_state = "playing"
                elif event.key == pygame.K_q:
                    running = False

    if game_state == "playing":
        keys = pygame.key.get_pressed()
        dx = 0
        dy = 0

        if keys[pygame.K_LEFT]:
            dx = -1
        elif keys[pygame.K_RIGHT]:
            dx = 1
        elif keys[pygame.K_UP]:
            dy = -1
        elif keys[pygame.K_DOWN]:
            dy = 1

        player.move(dx, dy, walls)

        current_time = pygame.time.get_ticks()
        enemy_frozen = current_time < freeze_end_time

        if not enemy_frozen:
            enemy.move(walls, player.rect)

        for treasure in treasures[:]:
            if player.rect.colliderect(treasure):
                treasures.remove(treasure)
                score += 1
                collect_sound.play()

        for powerup in powerups:
            if not powerup.collected and player.rect.colliderect(powerup.rect):
                powerup.collected = True
                freeze_end_time = pygame.time.get_ticks() + FREEZE_DURATION
                powerup_sound.play()

        if len(treasures) == 0:
            exit_unlocked = True

        if hit_cooldown > 0:
            hit_cooldown -= 1

        if player.rect.colliderect(enemy.rect) and hit_cooldown == 0:
            lives -= 1
            hit_sound.play()
            hit_cooldown = 60
            if lives <= 0:
                game_state = "game_over"

        if exit_unlocked and player.rect.colliderect(exit_rect):
            if current_level < max_levels - 1:
                current_level += 1
                player, enemy, walls, treasures, powerups, exit_rect, score, total_treasures, exit_unlocked, start_time, freeze_end_time, lives, hit_cooldown = reset_level(current_level)
            else:
                win_sound.play()
                game_state = "final_win"

    elapsed_time = 0
    if game_state in ["playing", "game_over", "final_win"]:
        elapsed_time = (pygame.time.get_ticks() - start_time) // 1000

    screen.fill(DARK_BG)

    if game_state == "start":
        title = big_font.render("TREASURE HUNT MAZE", True, WHITE)
        line1 = medium_font.render("Collect all treasures and escape", True, GOLD)
        line2 = font.render("Arrow Keys = Move", True, WHITE)
        line3 = font.render("Cyan power-up freezes enemy", True, WHITE)
        line4 = font.render("You have 3 lives", True, WHITE)
        line5 = font.render("Press SPACE to Start", True, GREEN)

        screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 170))
        screen.blit(line1, (WIDTH // 2 - line1.get_width() // 2, 250))
        screen.blit(line2, (WIDTH // 2 - line2.get_width() // 2, 320))
        screen.blit(line3, (WIDTH // 2 - line3.get_width() // 2, 360))
        screen.blit(line4, (WIDTH // 2 - line4.get_width() // 2, 400))
        screen.blit(line5, (WIDTH // 2 - line5.get_width() // 2, 460))

    else:
        for wall in walls:
            screen.blit(wall_img, wall)

        for treasure in treasures:
            screen.blit(treasure_img, treasure)

        for powerup in powerups:
            powerup.draw(screen)

        if exit_unlocked:
            screen.blit(exit_open_img, exit_rect)
        else:
            screen.blit(exit_locked_img, exit_rect)

        player.draw(screen)
        enemy.draw(screen)

        draw_torch(screen, player.rect)

        current_time = pygame.time.get_ticks()
        freeze_left = max(0, (freeze_end_time - current_time) // 1000)

        score_text = font.render(f"Score: {score}/{total_treasures}", True, WHITE)
        timer_text = font.render(f"Time: {elapsed_time}s", True, WHITE)
        level_text = font.render(f"Level: {current_level + 1}/{max_levels}", True, WHITE)
        exit_text = font.render("Exit Open" if exit_unlocked else "Exit Locked", True, WHITE)
        freeze_text = font.render(f"Freeze: {freeze_left}s", True, WHITE)
        lives_text = font.render(f"Lives: {lives}", True, WHITE)

        screen.blit(score_text, (10, 10))
        screen.blit(timer_text, (10, 40))
        screen.blit(level_text, (10, 70))
        screen.blit(exit_text, (10, 100))
        screen.blit(freeze_text, (10, 130))
        screen.blit(lives_text, (10, 160))

        if game_state == "game_over":
            over_text = big_font.render("GAME OVER", True, WHITE)
            restart_text = font.render("Press R to Restart or Q to Quit", True, WHITE)
            screen.blit(over_text, (WIDTH // 2 - over_text.get_width() // 2, HEIGHT // 2 - 40))
            screen.blit(restart_text, (WIDTH // 2 - restart_text.get_width() // 2, HEIGHT // 2 + 20))

        elif game_state == "final_win":
            win_text = big_font.render("YOU BEAT ALL LEVELS!", True, WHITE)
            restart_text = font.render("Press R to Play Again or Q to Quit", True, WHITE)
            screen.blit(win_text, (WIDTH // 2 - win_text.get_width() // 2, HEIGHT // 2 - 40))
            screen.blit(restart_text, (WIDTH // 2 - restart_text.get_width() // 2, HEIGHT // 2 + 20))

    pygame.display.flip()

pygame.quit()
sys.exit()