import time
import pygame
import constants


def create_bricks(level=1):
    bricks = []
    for row in range(constants.BRICK_ROWS):
        for col in range(constants.BRICK_COLS):
            x = constants.BRICK_LEFT + col * (constants.BRICK_W + constants.BRICK_PAD)
            y = constants.BRICK_TOP + row * (constants.BRICK_H + constants.BRICK_PAD)
            hp = 2 if (row == 0 and level >= 3) else 1
            bricks.append({"rect": pygame.Rect(x, y, constants.BRICK_W, constants.BRICK_H),
                           "hp": hp, "row": row})
    return bricks


class Player:
    def __init__(self, name, left_key, right_key, alt_left=None, alt_right=None):
        self.name = name
        self.left_key = left_key
        self.right_key = right_key
        self.alt_left = alt_left
        self.alt_right = alt_right
        self.paddle_x = (constants.SIZE - constants.PADDLE_W) / 2
        self.ball_x = constants.SIZE / 2
        self.ball_y = constants.SIZE / 3
        self.ball_dx = constants.BALL_SPEED
        self.ball_dy = constants.BALL_SPEED
        self.bricks = []
        self.lives = 3
        self.score = 0
        self.level = 1
        self.start_time = None
        self.finish_time = None
        self.time_penalty = 0

    def reset_ball(self):
        self.ball_x = constants.SIZE / 2
        self.ball_y = constants.SIZE / 3
        self.ball_dx = constants.BALL_SPEED
        self.ball_dy = constants.BALL_SPEED

    def init_bricks(self, use_levels=True):
        self.bricks = create_bricks(self.level if use_levels else 1)

    def elapsed_time(self):
        if self.start_time is None:
            return 0.0
        end = self.finish_time if self.finish_time else time.time()
        return end - self.start_time + self.time_penalty


def update_player(player, keys):
    """Update one player's physics. Returns True if player lost their last life."""
    # Paddle movement
    if keys[player.left_key] or (player.alt_left and keys[player.alt_left]):
        player.paddle_x -= constants.PADDLE_SPEED
    if keys[player.right_key] or (player.alt_right and keys[player.alt_right]):
        player.paddle_x += constants.PADDLE_SPEED
    player.paddle_x = max(0, min(constants.SIZE - constants.PADDLE_W, player.paddle_x))

    # Ball movement
    player.ball_x += player.ball_dx
    player.ball_y += player.ball_dy

    # Wall collisions
    if player.ball_x - constants.BALL_SIZE / 2 <= 0:
        player.ball_x = constants.BALL_SIZE / 2
        player.ball_dx = abs(player.ball_dx)
    if player.ball_x + constants.BALL_SIZE / 2 >= constants.SIZE:
        player.ball_x = constants.SIZE - constants.BALL_SIZE / 2
        player.ball_dx = -abs(player.ball_dx)
    if player.ball_y - constants.BALL_SIZE / 2 <= 0:
        player.ball_y = constants.BALL_SIZE / 2
        player.ball_dy = abs(player.ball_dy)

    # Brick collision
    ball_rect = pygame.Rect(
        player.ball_x - constants.BALL_SIZE / 2, player.ball_y - constants.BALL_SIZE / 2,
        constants.BALL_SIZE, constants.BALL_SIZE
    )
    for brick in player.bricks[:]:
        if ball_rect.colliderect(brick["rect"]):
            brick["hp"] -= 1
            if brick["hp"] <= 0:
                player.bricks.remove(brick)
            player.score += 1
            if (abs(ball_rect.bottom - brick["rect"].top) <= abs(player.ball_dy) + 2 or
                    abs(ball_rect.top - brick["rect"].bottom) <= abs(player.ball_dy) + 2):
                player.ball_dy = -player.ball_dy
            else:
                player.ball_dx = -player.ball_dx
            break

    # Paddle collision
    if player.ball_dy > 0:
        ball_bottom = player.ball_y + constants.BALL_SIZE / 2
        if (ball_bottom >= constants.PADDLE_Y
                and ball_bottom <= constants.PADDLE_Y + constants.PADDLE_H
                and player.ball_x >= player.paddle_x
                and player.ball_x <= player.paddle_x + constants.PADDLE_W):
            player.ball_y = constants.PADDLE_Y - constants.BALL_SIZE / 2
            player.ball_dy = -abs(player.ball_dy)

    # Bottom edge — lose a life
    if player.ball_y - constants.BALL_SIZE / 2 > constants.SIZE:
        player.lives -= 1
        player.time_penalty += 2
        if player.lives <= 0:
            return True
        player.reset_ball()

    return False


def draw_player_area(player, x_offset):
    """Draw one player's paddle, bricks, and ball at the given x offset."""
    screen = constants.screen

    # Paddle
    pygame.draw.rect(screen, constants.BLUE,
                     (x_offset + player.paddle_x, constants.PADDLE_Y,
                      constants.PADDLE_W, constants.PADDLE_H))

    # Bricks
    for brick in player.bricks:
        color = constants.BRICK_COLORS[brick["row"] % len(constants.BRICK_COLORS)]
        r = brick["rect"]
        pygame.draw.rect(screen, color, (x_offset + r.x, r.y, r.w, r.h))
        if brick["hp"] > 1:
            pygame.draw.rect(screen, constants.DARK_RED, (x_offset + r.x, r.y, r.w, r.h), 4)

    # Ball
    pygame.draw.rect(screen, constants.WHITE, (
        x_offset + player.ball_x - constants.BALL_SIZE / 2,
        player.ball_y - constants.BALL_SIZE / 2,
        constants.BALL_SIZE, constants.BALL_SIZE
    ))
