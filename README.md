# 2048 Game (Python + Tkinter)

This repository contains a complete implementation of the 2048 game with a GUI using Python and Tkinter.

## Features
- Configurable board size (default 4x4)
- Start with two random tiles (2 or 4)
- Slide tiles up/down/left/right using keyboard (arrow keys) or WASD
- Tiles with same number merge and score updates
- After each move a new tile (2 or 4) appears at random empty position
- Game ends when player reaches 2048 or no moves left
- Restart game from GUI
- Modular code with functional-style move operations
- Unit tests for core game logic (`pytest`)

## Files
- `main.py` - entry point to run the GUI
- `game.py` - pure game logic (functions that operate on board states)
- `gui.py` - Tkinter GUI, connects input & display to game logic
- `test_game.py` - unit tests for `game.py` (uses `pytest`)
- `requirements.txt` - dependencies (only standard library)
- `README.md` - this file

## How to run
1. Ensure Python 3.8+ installed.
2. Install pytest to run tests (optional for playing):
