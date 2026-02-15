import sys
import pygame
import constants


def home_screen():
    """Show home screen. Returns 1 (single) or 2 (two player)."""
    constants.set_screen(False)
    btn_w, btn_h = 500, 120
    sp_rect = pygame.Rect(constants.SIZE // 2 - btn_w // 2,
                           constants.SIZE // 2 - btn_h - 30, btn_w, btn_h)
    tp_rect = pygame.Rect(constants.SIZE // 2 - btn_w // 2,
                           constants.SIZE // 2 + 30, btn_w, btn_h)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if sp_rect.collidepoint(event.pos):
                    return 1
                if tp_rect.collidepoint(event.pos):
                    return 2

        constants.screen.fill(constants.BLACK)
        title = constants.big_font.render("Paddle Ball", True, constants.WHITE)
        constants.screen.blit(title, (constants.SIZE // 2 - title.get_width() // 2,
                                      constants.SIZE // 4 - title.get_height() // 2))

        mx, my = pygame.mouse.get_pos()

        sp_color = constants.WHITE if sp_rect.collidepoint(mx, my) else constants.GRAY
        pygame.draw.rect(constants.screen, sp_color, sp_rect, 4)
        sp_text = constants.font.render("Single Player", True, sp_color)
        constants.screen.blit(sp_text, (sp_rect.centerx - sp_text.get_width() // 2,
                                        sp_rect.centery - sp_text.get_height() // 2))

        tp_color = constants.WHITE if tp_rect.collidepoint(mx, my) else constants.GRAY
        pygame.draw.rect(constants.screen, tp_color, tp_rect, 4)
        tp_text = constants.font.render("Two Player", True, tp_color)
        constants.screen.blit(tp_text, (tp_rect.centerx - tp_text.get_width() // 2,
                                        tp_rect.centery - tp_text.get_height() // 2))

        pygame.display.flip()
        constants.clock.tick(30)


def single_player_mode_screen():
    """Choose between Infinite and Lives mode. Returns 'infinite', 'lives', or None (back)."""
    constants.set_screen(False)
    btn_w, btn_h = 500, 120
    inf_rect = pygame.Rect(constants.SIZE // 2 - btn_w // 2,
                            constants.SIZE // 2 - btn_h - 30, btn_w, btn_h)
    lives_rect = pygame.Rect(constants.SIZE // 2 - btn_w // 2,
                              constants.SIZE // 2 + 30, btn_w, btn_h)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return None
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if inf_rect.collidepoint(event.pos):
                    return "infinite"
                if lives_rect.collidepoint(event.pos):
                    return "lives"

        constants.screen.fill(constants.BLACK)
        title = constants.big_font.render("Single Player", True, constants.WHITE)
        constants.screen.blit(title, (constants.SIZE // 2 - title.get_width() // 2,
                                      constants.SIZE // 4 - title.get_height() // 2))

        mx, my = pygame.mouse.get_pos()

        inf_color = constants.WHITE if inf_rect.collidepoint(mx, my) else constants.GRAY
        pygame.draw.rect(constants.screen, inf_color, inf_rect, 4)
        inf_text = constants.font.render("Infinite Mode", True, inf_color)
        constants.screen.blit(inf_text, (inf_rect.centerx - inf_text.get_width() // 2,
                                         inf_rect.centery - inf_text.get_height() // 2))

        lives_color = constants.WHITE if lives_rect.collidepoint(mx, my) else constants.GRAY
        pygame.draw.rect(constants.screen, lives_color, lives_rect, 4)
        lives_text = constants.font.render("Lives Mode", True, lives_color)
        constants.screen.blit(lives_text, (lives_rect.centerx - lives_text.get_width() // 2,
                                           lives_rect.centery - lives_text.get_height() // 2))

        hint = constants.small_font.render("Escape to go back", True, constants.GRAY)
        constants.screen.blit(hint, (constants.SIZE // 2 - hint.get_width() // 2,
                                     constants.SIZE // 2 + btn_h + 60))

        pygame.display.flip()
        constants.clock.tick(30)


def name_entry_screen():
    """Get names for two players. Returns (name1, name2) or None to go back."""
    constants.set_screen(False)
    names = ["", ""]
    active = 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return None
                elif event.key == pygame.K_RETURN:
                    if active == 0:
                        if not names[0].strip():
                            names[0] = "Player 1"
                        active = 1
                    else:
                        if not names[1].strip():
                            names[1] = "Player 2"
                        return (names[0].strip(), names[1].strip())
                elif event.key == pygame.K_BACKSPACE:
                    names[active] = names[active][:-1]
                elif event.unicode and event.unicode.isprintable() and len(names[active]) < 20:
                    names[active] += event.unicode

        constants.screen.fill(constants.BLACK)
        title = constants.font.render("Enter Player Names", True, constants.WHITE)
        constants.screen.blit(title, (constants.SIZE // 2 - title.get_width() // 2,
                                      constants.SIZE // 3 - 120))

        box_w, box_h = 600, 80
        for i in range(2):
            label = constants.font.render(f"Player {i + 1} name:",
                                          True, constants.YELLOW if i == active else constants.GRAY)
            name_text = constants.font.render(names[i] + ("_" if i == active else ""),
                                              True, constants.WHITE)
            y = constants.SIZE // 3 + i * 200
            constants.screen.blit(label, (constants.SIZE // 2 - label.get_width() // 2, y))
            box_rect = pygame.Rect(constants.SIZE // 2 - box_w // 2, y + 80, box_w, box_h)
            border_color = constants.WHITE if i == active else constants.GRAY
            pygame.draw.rect(constants.screen, border_color, box_rect, 3)
            constants.screen.blit(name_text,
                                  (box_rect.x + 15,
                                   box_rect.y + (box_h - name_text.get_height()) // 2))

        hint = constants.small_font.render("Press Enter to confirm, Escape to go back",
                                           True, constants.GRAY)
        constants.screen.blit(hint, (constants.SIZE // 2 - hint.get_width() // 2,
                                     constants.SIZE // 3 + 480))

        pygame.display.flip()
        constants.clock.tick(30)


def wait_for_space(two_player=False):
    """Draw 'Press Space to Start' overlay and wait. Returns True if space, False if ESC."""
    total_w = constants.SIZE * 2 + constants.BORDER_W if two_player else constants.SIZE
    overlay = pygame.Surface((total_w, constants.SIZE), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 128))
    constants.screen.blit(overlay, (0, 0))
    text = constants.big_font.render("Press Space to Start", True, constants.WHITE)
    constants.screen.blit(text, (total_w // 2 - text.get_width() // 2,
                                 constants.SIZE // 2 - text.get_height() // 2))
    pygame.display.flip()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return False
                if event.key == pygame.K_SPACE:
                    return True
        constants.clock.tick(30)


def game_over_screen(player):
    """Single-player game over. Waits for R (menu) or Q (quit)."""
    constants.screen.fill(constants.BLACK)
    text = constants.big_font.render("GAME OVER", True, constants.RED)
    score_text = constants.font.render(
        f"Final Score: {player.score}  (Level {player.level})", True, constants.WHITE)
    hint = constants.font.render("Press R to return to menu or Q to quit", True, constants.GRAY)
    constants.screen.blit(text, (constants.SIZE // 2 - text.get_width() // 2,
                                 constants.SIZE // 3))
    constants.screen.blit(score_text, (constants.SIZE // 2 - score_text.get_width() // 2,
                                       constants.SIZE // 2))
    constants.screen.blit(hint, (constants.SIZE // 2 - hint.get_width() // 2,
                                  constants.SIZE // 2 + 80))
    pygame.display.flip()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    return
                if event.key in (pygame.K_q, pygame.K_ESCAPE):
                    pygame.quit()
                    sys.exit()
        constants.clock.tick(30)


def two_player_end_screen(p1, p2, winner, reason=""):
    """Two-player end screen. Waits for R (menu) or Q (quit)."""
    total_w = constants.SIZE * 2 + constants.BORDER_W

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    return
                if event.key in (pygame.K_q, pygame.K_ESCAPE):
                    pygame.quit()
                    sys.exit()

        constants.screen.fill(constants.BLACK)

        # Winner announcement
        if winner:
            win_surf = constants.big_font.render(f"{winner.name} Wins!", True, constants.GREEN)
        else:
            win_surf = constants.big_font.render("Draw!", True, constants.YELLOW)
        constants.screen.blit(win_surf, (total_w // 2 - win_surf.get_width() // 2, 150))

        # Reason line
        reason_surf = constants.small_font.render(reason, True, constants.GRAY)
        constants.screen.blit(reason_surf, (total_w // 2 - reason_surf.get_width() // 2, 280))

        # Player stats
        y = 400
        for p in [p1, p2]:
            is_winner = (p is winner)
            name_f = constants.big_font if is_winner else constants.font
            color = constants.GREEN if is_winner else constants.WHITE
            name_surf = name_f.render(p.name, True, color)
            constants.screen.blit(name_surf, (total_w // 2 - name_surf.get_width() // 2, y))
            y += name_surf.get_height() + 10

            for s in [f"Time: {p.elapsed_time():.1f}s",
                      f"Bricks remaining: {len(p.bricks)}",
                      f"Lives remaining: {p.lives}"]:
                surf = constants.font.render(s, True, constants.GRAY)
                constants.screen.blit(surf, (total_w // 2 - surf.get_width() // 2, y))
                y += surf.get_height() + 5
            y += 40

        hint = constants.font.render("Press R to return to menu or Q to quit",
                                     True, constants.GRAY)
        constants.screen.blit(hint, (total_w // 2 - hint.get_width() // 2,
                                     constants.SIZE - 150))

        pygame.display.flip()
        constants.clock.tick(30)
