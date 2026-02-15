import sys
import time
import pygame
import constants
from player import Player, update_player, draw_player_area
from screens import wait_for_space, game_over_screen, two_player_end_screen


def run_single_player():
    """Run single-player mode. Returns to main menu when done."""
    constants.set_screen(False)
    player = Player("Player", pygame.K_a, pygame.K_d, pygame.K_LEFT, pygame.K_RIGHT)
    player.init_bricks(use_levels=True)

    # Draw initial board then show space-to-start overlay
    constants.screen.fill(constants.BLACK)
    draw_player_area(player, 0)
    score_surf = constants.font.render(f"Score: {player.score}", True, constants.WHITE)
    level_surf = constants.font.render(f"Level: {player.level}", True, constants.YELLOW)
    lives_surf = constants.font.render(f"Lives: {player.lives}", True, constants.RED)
    constants.screen.blit(score_surf, (10, 10))
    constants.screen.blit(level_surf, (constants.SIZE // 2 - level_surf.get_width() // 2, 10))
    constants.screen.blit(lives_surf, (constants.SIZE - lives_surf.get_width() - 10, 10))
    if not wait_for_space(False):
        return

    # Main game loop
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return

        keys = pygame.key.get_pressed()
        dead = update_player(player, keys)

        if dead:
            game_over_screen(player)
            return

        # Level up when all bricks cleared
        if not player.bricks:
            player.level += 1
            player.init_bricks(use_levels=True)
            player.reset_ball()

        # Draw
        constants.screen.fill(constants.BLACK)
        draw_player_area(player, 0)
        score_surf = constants.font.render(f"Score: {player.score}", True, constants.WHITE)
        level_surf = constants.font.render(f"Level: {player.level}", True, constants.YELLOW)
        lives_surf = constants.font.render(f"Lives: {player.lives}", True, constants.RED)
        constants.screen.blit(score_surf, (10, 10))
        constants.screen.blit(level_surf, (constants.SIZE // 2 - level_surf.get_width() // 2, 10))
        constants.screen.blit(lives_surf, (constants.SIZE - lives_surf.get_width() - 10, 10))
        pygame.display.flip()
        constants.clock.tick(constants.BASE_FPS + (player.level - 1) * constants.FPS_INCREMENT)


def run_infinite_mode():
    """Run infinite single-player mode. No lives, no FPS increase, plays until ESC."""
    constants.set_screen(False)
    player = Player("Player", pygame.K_a, pygame.K_d, pygame.K_LEFT, pygame.K_RIGHT)
    player.lives = -1  # sentinel: infinite
    player.init_bricks(use_levels=False)

    # Draw initial board then show space-to-start overlay
    constants.screen.fill(constants.BLACK)
    draw_player_area(player, 0)
    score_surf = constants.font.render(f"Score: {player.score}", True, constants.WHITE)
    constants.screen.blit(score_surf, (10, 10))
    if not wait_for_space(False):
        return

    # Main game loop
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return

        keys = pygame.key.get_pressed()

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
            player.ball_x - constants.BALL_SIZE / 2,
            player.ball_y - constants.BALL_SIZE / 2,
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

        # Bottom edge — just respawn
        if player.ball_y - constants.BALL_SIZE / 2 > constants.SIZE:
            player.reset_ball()

        # Respawn bricks when all cleared
        if not player.bricks:
            player.level += 1
            player.init_bricks(use_levels=False)
            player.reset_ball()

        # Draw
        constants.screen.fill(constants.BLACK)
        draw_player_area(player, 0)
        score_surf = constants.font.render(f"Score: {player.score}", True, constants.WHITE)
        level_surf = constants.font.render(f"Round: {player.level}", True, constants.YELLOW)
        constants.screen.blit(score_surf, (10, 10))
        constants.screen.blit(level_surf, (constants.SIZE - level_surf.get_width() - 10, 10))
        pygame.display.flip()
        constants.clock.tick(constants.BASE_FPS)


def run_two_player(name1, name2):
    """Run two-player mode. Returns to main menu when done."""
    constants.set_screen(True)
    p1 = Player(name1, pygame.K_a, pygame.K_d)
    p2 = Player(name2, pygame.K_LEFT, pygame.K_RIGHT)
    p1.init_bricks(use_levels=False)
    p2.init_bricks(use_levels=False)

    # Each player starts independently — ball frozen until they press their start key
    p1_started = False
    p2_started = False
    p1_start_text = constants.font.render("Press S to Start", True, constants.WHITE)
    p2_start_text = constants.font.render("Press Space to Start", True, constants.WHITE)
    overlay = pygame.Surface((constants.SIZE, constants.SIZE), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 128))

    # Main game loop
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return
                if not p1_started and event.key == pygame.K_s:
                    p1_started = True
                    p1.start_time = time.time()
                if not p2_started and event.key == pygame.K_SPACE:
                    p2_started = True
                    p2.start_time = time.time()

        keys = pygame.key.get_pressed()
        # Only update players who have started and haven't finished
        p1_finished = getattr(p1, '_finished', False)
        p2_finished = getattr(p2, '_finished', False)

        if p1_started and not p1_finished:
            p1_dead = update_player(p1, keys)
            if p1_dead or len(p1.bricks) == 0:
                p1._finished = True
                p1._cleared = len(p1.bricks) == 0
                p1.finish_time = time.time()
                p1_finished = True

        if p2_started and not p2_finished:
            p2_dead = update_player(p2, keys)
            if p2_dead or len(p2.bricks) == 0:
                p2._finished = True
                p2._cleared = len(p2.bricks) == 0
                p2.finish_time = time.time()
                p2_finished = True

        # Game ends only when both players have finished
        if p1_finished and p2_finished:
            p1_cleared = p1._cleared
            p2_cleared = p2._cleared

            if p1_cleared and p2_cleared:
                # Both cleared — faster time wins
                if p1.elapsed_time() < p2.elapsed_time():
                    winner = p1
                    reason = f"Cleared faster ({p1.elapsed_time():.1f}s vs {p2.elapsed_time():.1f}s)"
                elif p2.elapsed_time() < p1.elapsed_time():
                    winner = p2
                    reason = f"Cleared faster ({p2.elapsed_time():.1f}s vs {p1.elapsed_time():.1f}s)"
                else:
                    winner = None
                    reason = "Both cleared in the same time!"
            elif p1_cleared:
                winner = p1
                reason = f"Cleared all bricks while {p2.name} lost all lives"
            elif p2_cleared:
                winner = p2
                reason = f"Cleared all bricks while {p1.name} lost all lives"
            else:
                # Both lost — more bricks broken wins
                p1_broken = constants.BRICK_ROWS * constants.BRICK_COLS - len(p1.bricks)
                p2_broken = constants.BRICK_ROWS * constants.BRICK_COLS - len(p2.bricks)
                if p1_broken > p2_broken:
                    winner = p1
                    reason = f"Broke more bricks ({p1_broken} vs {p2_broken})"
                elif p2_broken > p1_broken:
                    winner = p2
                    reason = f"Broke more bricks ({p2_broken} vs {p1_broken})"
                else:
                    winner = None
                    reason = f"Both broke the same number of bricks ({p1_broken})"

            two_player_end_screen(p1, p2, winner, reason)
            return

        # Draw
        constants.screen.fill(constants.BLACK)
        draw_player_area(p1, 0)
        pygame.draw.rect(constants.screen, constants.GRAY,
                         (constants.SIZE, 0, constants.BORDER_W, constants.SIZE))
        draw_player_area(p2, constants.SIZE + constants.BORDER_W)

        # HUD
        for p, xo in [(p1, 0), (p2, constants.SIZE + constants.BORDER_W)]:
            n = constants.font.render(p.name, True, constants.WHITE)
            l = constants.font.render(f"Lives: {p.lives}", True, constants.RED)
            t = constants.font.render(f"Time: {p.elapsed_time():.1f}s", True, constants.YELLOW)
            broken = constants.BRICK_ROWS * constants.BRICK_COLS - len(p.bricks)
            b = constants.font.render(
                f"Blocks: {broken}/{constants.BRICK_ROWS * constants.BRICK_COLS}",
                True, constants.GREEN)
            constants.screen.blit(n, (xo + 10, 10))
            constants.screen.blit(l, (xo + 10, 70))
            constants.screen.blit(t, (xo + constants.SIZE - t.get_width() - 10, 10))
            constants.screen.blit(b, (xo + constants.SIZE - b.get_width() - 10, 70))

        # Per-player overlays (not started / finished)
        p1_finished = getattr(p1, '_finished', False)
        p2_finished = getattr(p2, '_finished', False)
        if not p1_started:
            constants.screen.blit(overlay, (0, 0))
            constants.screen.blit(p1_start_text,
                                  (constants.SIZE // 2 - p1_start_text.get_width() // 2,
                                   constants.SIZE // 2 - p1_start_text.get_height() // 2))
        elif p1_finished:
            constants.screen.blit(overlay, (0, 0))
            if p1._cleared:
                ft = constants.font.render(f"Cleared! {p1.elapsed_time():.1f}s",
                                           True, constants.GREEN)
            else:
                ft = constants.font.render(f"Game Over! {p1.elapsed_time():.1f}s",
                                           True, constants.RED)
            constants.screen.blit(ft, (constants.SIZE // 2 - ft.get_width() // 2,
                                       constants.SIZE // 2 - ft.get_height() // 2))
        if not p2_started:
            p2_off = constants.SIZE + constants.BORDER_W
            constants.screen.blit(overlay, (p2_off, 0))
            constants.screen.blit(p2_start_text,
                                  (p2_off + constants.SIZE // 2 - p2_start_text.get_width() // 2,
                                   constants.SIZE // 2 - p2_start_text.get_height() // 2))
        elif p2_finished:
            p2_off = constants.SIZE + constants.BORDER_W
            constants.screen.blit(overlay, (p2_off, 0))
            if p2._cleared:
                ft = constants.font.render(f"Cleared! {p2.elapsed_time():.1f}s",
                                           True, constants.GREEN)
            else:
                ft = constants.font.render(f"Game Over! {p2.elapsed_time():.1f}s",
                                           True, constants.RED)
            constants.screen.blit(ft, (p2_off + constants.SIZE // 2 - ft.get_width() // 2,
                                       constants.SIZE // 2 - ft.get_height() // 2))

        pygame.display.flip()
        constants.clock.tick(constants.BASE_FPS)
