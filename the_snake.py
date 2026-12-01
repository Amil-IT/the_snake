"""Игра «Змейка» на Pygame."""
from random import randint, choice
from pathlib import Path


import pygame

# THAT'S MY FIRST PROJECT

# Константы для размеров поля и сетки:
SCREEN_WIDTH, SCREEN_HEIGHT = 640, 480
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

# Переменная для загрузки изображения змейки
assets = Path(__file__).parent / 'assets'

# Направления движения:
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

# Цвет фона - черный:
BOARD_BACKGROUND_COLOR = (0, 0, 0)

# Цвет границы ячейки
BORDER_COLOR = (93, 216, 228)

# Цвет яблока
APPLE_COLOR = (255, 0, 0)

# ВСЕ ЦВЕТА ЗМЕЙКИ
SNAKE_COLORS = [(0, 255, 0), (0, 0, 255), (255, 255, 255),
                (255, 255, 0), (255, 165, 0)]

# Скорость движения змейки:
SPEED = 10

# Настройка игрового окна:
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), 0, 32)

# Заголовок окна игрового поля:
pygame.display.set_caption('Змейка')

# Настройка времени:
clock = pygame.time.Clock()


# Тут опишите все классы игры.
class GameObject:
    """СОЗДАНИЕ ОСНОВНОГО КЛАССА GAMEOBJECT."""

    def __init__(self):
        """СОЗДАНИЕ МЕТОДА __init__, ДЛЯ ПРИСВАИВАНИЯ НАЧАЛЬНЫХ АТРИБУТОВ."""
        self.position = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        self.body_color = None

    def draw(self):
        """Отрисовывает объект на игровом поле."""
        pass


class Apple(GameObject):
    """СОЗДАНИЯ КЛАССА APPLE, КОТОРАЯ НАСЛЕДУЕТ АТРИБУТЫ GAMEOBJECT."""

    def __init__(self):
        """СОЗДАНИЯ МЕТОДА __init__, ДЛЯ ПРИСВАИВАНИЯ НАЧАЛЬНЫХ АТРИБУТОВ."""
        super().__init__()
        self.body_color = APPLE_COLOR
        self.randomize_position()
        self.image = pygame.image.load('assets/apple.png')
        self.image = pygame.transform.smoothscale(
            self.image, (GRID_SIZE, GRID_SIZE)
        )

    def randomize_position(self):
        """ФУНКЦИЯ ДЛЯ СОЗДАНИЯ СЛУЧАЙНЫХ КООРДИНАТ ЯБЛОКА."""
        self.position = (randint(0, GRID_WIDTH - 1) * GRID_SIZE,
                         randint(0, GRID_HEIGHT - 1) * GRID_SIZE)

    def draw(self):
        """ФУНКЦИЯ ДЛЯ РИСОВАНИЯ ЯБЛОКА."""
        screen.blit(self.image, self.position)


class Snake(GameObject):
    """CОЗДАНИЕ КЛАССА SNAKE, КОТОРАЯ НАСЛЕДУЕТ АТРИБУТЫ GAMEOBJECT."""

    def __init__(self):
        """СОЗДАНИЯ МЕТОДА __init__, ДЛЯ ПРИСВАИВАНИЯ НАЧАЛЬНЫХ АТРИБУТОВ."""
        super().__init__()
        self.last = None
        self.length = 1
        self.positions = [self.position]
        self.direction = RIGHT
        self.next_direction = None
        self.body_color = choice(SNAKE_COLORS)
        # Функция загрузки изображения змейки

        def load_snake_image(filename):
            image = pygame.image.load(assets / filename).convert_alpha()
            return pygame.transform.smoothscale(image, (GRID_SIZE, GRID_SIZE))

        self.head_images = {
            UP: load_snake_image('head_up.png'),
            DOWN: load_snake_image('head_down.png'),
            LEFT: load_snake_image('head_left.png'),
            RIGHT: load_snake_image('head_right.png'),
        }

        self.tail_images = {
            UP: load_snake_image('end_up.png'),
            DOWN: load_snake_image('end_down.png'),
            LEFT: load_snake_image('end_left.png'),
            RIGHT: load_snake_image('end_right.png'),
        }

        self.body_image = load_snake_image('Snake_middle.png')

    def update_color(self):
        """Выбор нового цвета для змейки."""
        self.body_color = choice(SNAKE_COLORS)

    def update_direction(self):
        """Применяет выбранное направление движения."""
        if self.next_direction:
            self.direction = self.next_direction
            self.next_direction = None

    def move(self):
        """Функция для движения змейки."""
        head_x, head_y = self.positions[0]
        direction_x, direction_y = self.direction
        new_head_x = (head_x + direction_x * GRID_SIZE) % SCREEN_WIDTH
        new_head_y = (head_y + direction_y * GRID_SIZE) % SCREEN_HEIGHT
        (self.positions).insert(0, (new_head_x, new_head_y))
        if len(self.positions) > self.length:
            self.last = (self.positions).pop()
        else:
            self.last = None

    def get_head_position(self):
        """ФУНКЦИЯ, КОТОРАЯ ВОЗРВАЩАЕТ ПОЗИЦИЮ ГОЛОВЫ ЗМЕЙКИЮ."""
        return self.positions[0]

    def reset(self):
        """ФУНКЦИЯ СБРАСЫВАНИЯ ПРОГРЕССА."""
        self.length = 1
        self.direction = RIGHT
        self.positions = [(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)]
        self.next_direction = None
        self.last = None

    def draw(self):
        """ФУНКЦИЯ РИСОВАНИЯ ЗМЕЙКИ."""
        # Тело: все клетки между головой и хвостом.
        for position in self.positions[1:-1]:
            screen.blit(self.body_image, position)

        # Голова.
        head_x, head_y = self.positions[0]
        if len(self.positions) > 1:
            neck_size = 4
            edge = GRID_SIZE - neck_size

            neck_rect = {
                UP: (head_x, head_y + edge, GRID_SIZE, neck_size),
                DOWN: (head_x, head_y, GRID_SIZE, neck_size),
                LEFT: (head_x + edge, head_y, neck_size, GRID_SIZE),
                RIGHT: (head_x, head_y, neck_size, GRID_SIZE),
            }[self.direction]

            body_color = self.body_image.get_at((0, 0))
            screen.fill(body_color, neck_rect)

        head_image = self.head_images[self.direction]
        screen.blit(head_image, (head_x, head_y))

        # Хвост появляется, когда длина больше 1.
        if len(self.positions) > 1:
            tail_x, tail_y = self.positions[-1]
            before_tail_x, before_tail_y = self.positions[-2]

            difference_x = tail_x - before_tail_x
            difference_y = tail_y - before_tail_y

            # Учёт перехода змейки через край игрового поля.
            if difference_x > GRID_SIZE:
                difference_x -= SCREEN_WIDTH
            elif difference_x < -GRID_SIZE:
                difference_x += SCREEN_WIDTH

            if difference_y > GRID_SIZE:
                difference_y -= SCREEN_HEIGHT
            elif difference_y < -GRID_SIZE:
                difference_y += SCREEN_HEIGHT

            tail_direction = (
                difference_x // GRID_SIZE,
                difference_y // GRID_SIZE,
            )

            tail_image = self.tail_images[tail_direction]
            screen.blit(tail_image, self.positions[-1])


def handle_keys(game_object):
    """ФУНКЦИЯ ОБРАБОТКИ ДЕЙСТВИЙ ПОЛЬЗОВАТЕЛЯ."""
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and game_object.direction != DOWN:
                game_object.next_direction = UP
            elif event.key == pygame.K_DOWN and game_object.direction != UP:
                game_object.next_direction = DOWN
            elif event.key == pygame.K_LEFT and game_object.direction != RIGHT:
                game_object.next_direction = LEFT
            elif event.key == pygame.K_RIGHT and game_object.direction != LEFT:
                game_object.next_direction = RIGHT


def main():
    """ОСНОВНАЯ ФУНКЦИЯ ИГРЫ."""
    # Инициализация PyGame:
    pygame.init()

    # Тут нужно создать экземпляры классов.
    snake = Snake()
    apples = []

    # Создание переменной скорости змейки
    current_speed = SPEED

    # Количество съеденных яблок
    apples_eaten = 0

    while True:
        clock.tick(current_speed)
        # Обработка нажатий клавиш
        handle_keys(snake)

        # Применение выбранное направление
        snake.update_direction()

        # Передвижение змеи
        snake.move()

        for one_apple in apples:
            if snake.get_head_position() == one_apple.position:
                snake.update_color()
                snake.length += 1
                apples_eaten += 1
                if current_speed < 50:
                    current_speed += 1
                apples.remove(one_apple)
                break

        if snake.get_head_position() in snake.positions[1:]:
            snake.reset()
            screen.fill(BOARD_BACKGROUND_COLOR)
            snake.draw()
            current_speed = SPEED
            apples_eaten = 0
            apples = []

        # Очистка экрана
        screen.fill(BOARD_BACKGROUND_COLOR)
        # Рисование змеи
        snake.draw()

        # Добавление и проверка наложения яблок друг на друга
        if len(apples) == 0:
            occuped_positions = snake.positions.copy()
            for _ in range(1 + apples_eaten // 20):
                new_apple = Apple()

                while new_apple.position in occuped_positions:
                    new_apple.randomize_position()

                apples.append(new_apple)
                occuped_positions.append(new_apple.position)

        # Рисование яблоков
        for one_apple in apples:
            one_apple.draw()

        pygame.display.update()


if __name__ == '__main__':
    main()
# Проект завершен
