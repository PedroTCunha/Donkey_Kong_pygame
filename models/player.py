import pygame
from utils.constants import RED


class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
