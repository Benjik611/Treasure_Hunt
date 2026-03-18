import pygame
import os
from settings import TILE_SIZE, PLAYER_SPEED


class Player:
    def __init__(self, x, y):
        self.width = TILE_SIZE - 10
        self.height = TILE_SIZE - 10
        self.rect = pygame.Rect(x + 5, y + 5, self.width, self.height)
        self.speed = PLAYER_SPEED

        image_path = os.path.join("assets", "player.png")
        self.image = pygame.image.load(image_path).convert_alpha()
        self.image = pygame.transform.scale(self.image, (self.width, self.height))

    def move(self, dx, dy, walls):
        self.rect.x += dx * self.speed
        for wall in walls:
            if self.rect.colliderect(wall):
                if dx > 0:
                    self.rect.right = wall.left
                if dx < 0:
                    self.rect.left = wall.right

        self.rect.y += dy * self.speed
        for wall in walls:
            if self.rect.colliderect(wall):
                if dy > 0:
                    self.rect.bottom = wall.top
                if dy < 0:
                    self.rect.top = wall.bottom

    def draw(self, screen):
        screen.blit(self.image, self.rect)