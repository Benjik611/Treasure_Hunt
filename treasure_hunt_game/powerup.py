import pygame
import os
from settings import TILE_SIZE


class FreezePowerUp:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x + 10, y + 10, TILE_SIZE - 20, TILE_SIZE - 20)
        self.collected = False

        image_path = os.path.join("assets", "freeze.png")
        self.image = pygame.image.load(image_path).convert_alpha()
        self.image = pygame.transform.scale(self.image, (self.rect.width, self.rect.height))

    def draw(self, screen):
        if not self.collected:
            screen.blit(self.image, self.rect)