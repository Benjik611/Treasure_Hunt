import pygame
import random
import os
from settings import TILE_SIZE, ENEMY_SPEED, ENEMY_CHASE_SPEED


class Enemy:
    def __init__(self, x, y):
        self.width = TILE_SIZE - 10
        self.height = TILE_SIZE - 10
        self.rect = pygame.Rect(x + 5, y + 5, self.width, self.height)

        self.normal_speed = ENEMY_SPEED
        self.chase_speed = ENEMY_CHASE_SPEED
        self.speed = self.normal_speed

        self.directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        self.direction = random.choice(self.directions)
        self.move_counter = 0
        self.change_after = 25
        self.chase_distance = 160

        image_path = os.path.join("assets", "enemy.png")
        self.image = pygame.image.load(image_path).convert_alpha()
        self.image = pygame.transform.scale(self.image, (self.width, self.height))

    def choose_new_direction(self):
        self.direction = random.choice(self.directions)

    def move(self, walls, player_rect):
        dx_to_player = player_rect.centerx - self.rect.centerx
        dy_to_player = player_rect.centery - self.rect.centery

        distance = (dx_to_player ** 2 + dy_to_player ** 2) ** 0.5

        if distance < self.chase_distance:
            self.speed = self.chase_speed
            if abs(dx_to_player) > abs(dy_to_player):
                self.direction = (1, 0) if dx_to_player > 0 else (-1, 0)
            else:
                self.direction = (0, 1) if dy_to_player > 0 else (0, -1)
        else:
            self.speed = self.normal_speed
            self.move_counter += 1
            if self.move_counter >= self.change_after:
                self.move_counter = 0
                if random.randint(1, 3) == 1:
                    self.choose_new_direction()

        dx, dy = self.direction

        old_x = self.rect.x
        self.rect.x += dx * self.speed
        for wall in walls:
            if self.rect.colliderect(wall):
                self.rect.x = old_x
                self.choose_new_direction()
                break

        old_y = self.rect.y
        self.rect.y += dy * self.speed
        for wall in walls:
            if self.rect.colliderect(wall):
                self.rect.y = old_y
                self.choose_new_direction()
                break

    def draw(self, screen):
        screen.blit(self.image, self.rect)