from .GameObject import GameObject
from random import randint
import pygame


class Apple(GameObject):
    cell_size = 20
    screen_width = 24
    screen_length = 32

    def __init__(self):
        super().__init__()
        self.position: tuple = self.randomize_position()
        self.body_color: tuple = (255, 0, 0)

    def randomize_position(self) -> tuple:
        return (randint(0, Apple.screen_length - 1) * Apple.cell_size,
                randint(0, Apple.screen_width - 1) * Apple.cell_size
                )

    def draw(self, screen):
        x, y = self.position
        pygame.draw.rect(screen,
                         self.body_color,
                         (x, y, Apple.cell_size, Apple.cell_size)
                         )
