import pygame

pygame.init()

# Window
SIZE = 1500
BORDER_W = 20
screen = None
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 90)
big_font = pygame.font.SysFont(None, 180)
small_font = pygame.font.SysFont(None, 60)

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (220, 50, 50)
BLUE = (50, 100, 220)
GRAY = (180, 180, 180)
GREEN = (50, 200, 80)
ORANGE = (230, 150, 30)
YELLOW = (230, 220, 50)
DARK_RED = (140, 30, 30)

# Bricks
BRICK_ROWS = 5
BRICK_COLS = 10
BRICK_W = 130
BRICK_H = 40
BRICK_PAD = 10
BRICK_TOP = 120
BRICK_LEFT = (SIZE - (BRICK_COLS * (BRICK_W + BRICK_PAD) - BRICK_PAD)) / 2
BRICK_COLORS = [RED, ORANGE, YELLOW, GREEN, BLUE]

# Paddle
PADDLE_W = 250
PADDLE_H = 35
PADDLE_Y = SIZE - 100
PADDLE_SPEED = 18

# Ball
BALL_SIZE = 30
BALL_SPEED = 10

BASE_FPS = 60
FPS_INCREMENT = 10


def set_screen(two_player=False):
    global screen
    w = SIZE * 2 + BORDER_W if two_player else SIZE
    screen = pygame.display.set_mode((w, SIZE))
    pygame.display.set_caption("Paddle Ball")
