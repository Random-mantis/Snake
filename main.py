from GameLibs.Apple import Apple
from GameLibs.Snake import Snake
import pygame


def is_eaten(snake, apple):
    Head = snake.get_head_position()
    return Head == list(apple.position)


def check_apple(snake, apple):
    for i in snake.positions:
        if i == list(apple.position):
            return False
    return True


def correct_coords(snake, apple):
    while (not check_apple(snake, apple)):
        apple.position = apple.randomize_position()


def multiple_snake(snake):
    Tail = snake.positions[-1]
    pos = snake.positions
    match(snake.direction):
        case 'right':
            pos.append([Tail[0] - Snake.cell_size, Tail[1]])
        case 'left':
            pos.append([Tail[0] + Snake.cell_size, Tail[1]])
        case 'up':
            pos.append([Tail[0], Tail[1] + Snake.cell_size])
        case 'down':
            pos.append([Tail[0], Tail[1] - Snake.cell_size])
    snake.length += 1


def is_collision(snake):
    Head = snake.get_head_position()
    for i in snake.positions[1:]:
        if Head == i:
            return True
    return False


def handle_keys(snake, event):
    if event.type == pygame.KEYDOWN:
        match event.key:
            case pygame.K_DOWN:
                if snake.direction not in ('down', 'up'):
                    snake.next_direction = 'down'

            case pygame.K_UP:
                if snake.direction not in ('up', 'down'):
                    snake.next_direction = 'up'

            case pygame.K_LEFT:
                if snake.direction not in ('left', 'right'):
                    snake.next_direction = 'left'

            case pygame.K_RIGHT:
                if snake.direction not in ('right', 'left'):
                    snake.next_direction = 'right'


pygame.init()
screen = pygame.display.set_mode((640, 480))

clock = pygame.time.Clock()


pygame.display.set_caption('Змейка')

running = True

snake = Snake()
apple = Apple()


correct_coords(snake, apple)

eaten = False

while running:
    screen.fill((0, 0, 0))
    for event in pygame.event.get():
        handle_keys(snake, event)
        if event.type == pygame.QUIT:
            running = False

    for x in range(0, 641, 20):
        pygame.draw.line(
            screen,
            (23, 145, 135),
            (x, 0),
            (x, 480)
        )

    for y in range(0, 481, 20):
        pygame.draw.line(
            screen,
            (23, 145, 135),
            (0, y),
            (640, y)
        )

    if (is_eaten(snake, apple)):
        correct_coords(snake, apple)
        multiple_snake(snake)

    if is_collision(snake):
        snake.reset()
        correct_coords(snake, apple)

    snake.move()
    snake.draw(screen)
    apple.draw(screen)

    pygame.display.update()
    clock.tick(20)

pygame.quit()
