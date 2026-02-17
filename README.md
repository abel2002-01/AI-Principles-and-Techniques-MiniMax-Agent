# Minimax Game-Playing Agent (Tic-Tac-Toe)

This assignment implements a two-player, deterministic, turn-based, zero-sum, perfect-information game using the Minimax algorithm. The game chosen is Tic-Tac-Toe, and the agent assumes optimal play by the opponent.

## Features
- Minimax with optional alpha-beta pruning
- Human vs AI command-line interface
- Valid input handling and game termination detection
- Metrics: nodes expanded per AI move

## Run the game
```bash
cd /home/abel/robo/minimax_assignment
python -m src.cli
```

## Run tests
```bash
cd /home/abel/robo/minimax_assignment
python -m unittest discover -s tests
```

## Files
- `src/game.py` – game representation, rules, utility
- `src/minimax.py` – Minimax agent
- `src/cli.py` – human vs AI CLI
- `docs/report.md` – written report
- `tests/test_minimax.py` – automated tests

# AI-Principles-and-Techniques-MiniMax-Agent
