import pygame
from screens import home_screen, single_player_mode_screen, name_entry_screen
from game import run_single_player, run_infinite_mode, run_two_player


def main():
    while True:
        mode = home_screen()
        if mode == 1:
            sp_mode = single_player_mode_screen()
            if sp_mode is None:
                continue
            elif sp_mode == "infinite":
                run_infinite_mode()
            else:
                run_single_player()
        elif mode == 2:
            names = name_entry_screen()
            if names is None:
                continue
            run_two_player(names[0], names[1])

    pygame.quit()


main()
