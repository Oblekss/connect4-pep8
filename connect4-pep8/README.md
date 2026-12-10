# Connect 4 (PEP 8 Refactor)

A command-line Connect 4 game written in Python. This repository shows the
journey from the original code to a clean version that follows PEP 8.

## Files

| File | Description |
|------|-------------|
| `connect4_original.py` | The original game, unchanged |
| `connect4.py` | The refactored, PEP 8-compliant game |
| `lint_before.txt` | Linter output for the original file |
| `lint_after.txt` | Linter output for the refactored file |
| `REFLECTION.md` | Reflection on the PEP 8 refactoring task |

## How to run

Requires Python 3.8 or newer.

Run the refactored version:

    python connect4.py

Run the original version:

    python connect4_original.py

## How to play

Two players take turns dropping discs into a column. The first player to
connect four discs in a row (horizontally, vertically or diagonally) wins.

## Checking code style

    pip install flake8
    flake8 connect4.py

## Commit history

1. Original game and its lint report
2. PEP 8 refactored game and its lint report
3. README, reflection and .gitignore
