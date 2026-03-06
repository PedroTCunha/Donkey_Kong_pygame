import pygame
from utils.constants import RED

class Hammer(pygame.sprite.Sprite):
    def __init__(self, x, y, section_width):
        super().__init__()
        self.image = pygame.Surface((10, 10))
        self.image.fill(RED)
        self.rect = self.image.get_rect()
        self.rect.top = y
        self.rect.left = x * section_width
        self.used = False
