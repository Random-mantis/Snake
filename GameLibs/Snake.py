from .GameObject import GameObject
from typing import Union
import pygame


class Snake(GameObject):
    screen_width: int = 480
    screen_length: int = 640
    cell_size: int = 20

    def __init__(
        self,
        body_color: tuple = (0, 255, 0),
        direction: str = 'right'
    ):
        super().__init__()
        self.positions: list = [self.position]
        self.body_color: tuple = body_color
        self.direction: str = direction
        self.next_direction: Union[None, str] = None
        self.length = 1

    def update_direction(self, new_direction: str):
        self.next_direction = new_direction

    def get_head_position(self) -> list:
        return self.positions[0]

    def move(self):
        if self.next_direction is None:
            dir = self.direction
        else:
            dir = self.next_direction

        match dir:
            case 'right':
                head: list = self.get_head_position()
                new_head: list = [[head[0] + Snake.cell_size, head[1]]]
                self.positions: list = new_head + self.positions
                self.positions.pop(-1)
                if self.positions[0][0] >= Snake.screen_length:
                    self.positions[0][0] = 0

            case 'left':
                head: list = self.get_head_position()
                new_head: list = [[head[0] - Snake.cell_size, head[1]]]
                self.positions: list = new_head + self.positions
                self.positions.pop(-1)
                if self.positions[0][0] < 0:
                    self.positions[0][0] = (
                        Snake.screen_length - Snake.cell_size
                    )

            case 'up':
                head: list = self.get_head_position()
                new_head: list = [[head[0], head[1] - Snake.cell_size]]
                self.positions: list = new_head + self.positions
                self.positions.pop(-1)
                if self.positions[0][1] < 0:
                    self.positions[0][1] = (
                        Snake.screen_width - Snake.cell_size
                    )

            case 'down':
                head: list = self.get_head_position()
                new_head: list = [[head[0], head[1] + Snake.cell_size]]
                self.positions: list = new_head + self.positions
                self.positions.pop(-1)
                if self.positions[0][1] >= Snake.screen_width:
                    self.positions[0][1] = 0

        self.direction = dir
        self.next_direction = None

    def reset(self):
        self.positions = [self.position]
        self.direction = 'right'
        self.next_direction = None
        self.length = 0

    def draw(self, screen):
        for pos in self.positions:
            pygame.draw.rect(
                screen,
                self.body_color,
                (pos[0], pos[1], Snake.cell_size, Snake.cell_size)
            )
