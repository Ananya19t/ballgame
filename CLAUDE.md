# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Running

```
python main.py
```

Requires `pygame` (`pip install pygame`).

## Architecture

Multi-file Pygame breakout-style paddle ball game.

### File structure

- **`main.py`** — entry point, main menu loop
- **`constants.py`** — pygame init, all constants (colors, dimensions, speeds), mutable globals (`screen`, `clock`, fonts), `set_screen()`
- **`player.py`** — `Player` class, `create_bricks()`, `update_player()`, `draw_player_area()`
- **`screens.py`** — all menu and end screens: `home_screen()`, `single_player_mode_screen()`, `name_entry_screen()`, `wait_for_space()`, `game_over_screen()`, `two_player_end_screen()`
- **`game.py`** — game loop functions: `run_single_player()`, `run_infinite_mode()`, `run_two_player()`

### Shared state

Mutable globals (`screen`, `clock`, fonts) live in `constants.py`. All modules access them via `constants.screen`, `constants.clock`, etc. so reassignment by `set_screen()` is visible everywhere.

### Screens flow

1. **Home screen** (1500x1500) — "Single Player" / "Two Player" buttons, mouse click to select
2. **Single Player → Mode select** — "Infinite Mode" / "Lives Mode" buttons; ESC goes back
3. **Two Player → Name entry** — each player types their name, Enter to confirm; ESC goes back
4. **"Press Space to Start"** overlay before gameplay begins (per-player in two-player mode)
5. **Game over / End screen** — R to return to menu, Q to quit

### Player class (`player.py`)

`Player` encapsulates all per-player state: paddle position, ball position/velocity, bricks, lives, score, level, timer, key bindings. Supports alternate keys (`alt_left`/`alt_right`).

### Single-player modes (`game.py`)

- **Lives Mode**: 3 lives, levels with FPS scaling (`BASE_FPS + (level-1) * FPS_INCREMENT`), tough bricks (2 HP) at level 3+. Game over when all lives lost.
- **Infinite Mode**: No lives, constant 60 FPS, all bricks 1 HP. Ball respawns on drop. Bricks respawn when cleared (round counter). Plays until ESC.

Controls: Arrow keys or A/D.

### Two-player mode (`game.py`)

- Window resizes to 3020x1500 (1500 + 20px border + 1500), side-by-side play
- P1: A/D keys, presses S to start. P2: Arrow keys, presses Space to start
- Each player starts independently; their timer begins when they press their start key
- All bricks 1 HP, constant 60 FPS, no levels
- +2 second time penalty per life lost
- Each player plays to completion independently (finished side shows overlay)
- **Win conditions**:
  - Cleared beats lost — clearing all bricks always wins over losing all lives
  - Both cleared — faster time wins
  - Both lost — more bricks broken wins
- End screen shows winner, reason for winning, and per-player stats (time, bricks remaining, lives)

### Constants (`constants.py`)

- `SIZE = 1500` — play area dimensions
- `BORDER_W = 20` — two-player divider width
- `BRICK_ROWS = 5`, `BRICK_COLS = 10` — brick grid (50 total)
- `BASE_FPS = 60`, `FPS_INCREMENT = 10` — frame rate (lives mode only)
