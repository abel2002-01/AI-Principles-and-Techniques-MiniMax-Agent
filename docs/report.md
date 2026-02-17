# Design and Implementation of a Minimax Game-Playing Agent

**Course:** Artificial Intelligence (MSc in Artificial Intelligence)  
**Instructor:** Dr. Natnael Argaw Wondimu  
**Topic:** Adversarial Search – Minimax Algorithm

## 1. Introduction
This report documents the design and implementation of a Minimax-based agent for a two‑player adversarial game. The goal is to demonstrate optimal decision‑making under competition using game‑tree search and a utility‑driven evaluation of terminal outcomes. Tic‑Tac‑Toe was selected because it is deterministic, turn‑based, zero‑sum, and has perfect information, making it a clean, well‑studied environment for Minimax.

## 2. Game Selection and Properties
**Game:** Tic‑Tac‑Toe (3×3)  
**Properties:**
- Deterministic: no randomness in transitions.
- Turn‑based: exactly one player acts each turn.
- Zero‑sum: one player’s win is the other’s loss.
- Perfect information: all states are fully observable.

These properties match the theoretical requirements for classical Minimax.

## 3. Game Representation
### 3.1 State Representation
A state is a 9‑cell board represented as a list of 9 characters: `"X"`, `"O"`, or space for empty. Index mapping is row‑major:
```
0 1 2
3 4 5
6 7 8
```

### 3.2 Actions
Legal actions are all empty positions. An action places the current player’s symbol in one empty cell.

### 3.3 Terminal States
A state is terminal if:
- A player has three in a row (win), or
- All cells are filled (draw).

### 3.4 Utility Function
Utilities are defined from the AI player’s perspective:
- **Win:** +1
- **Loss:** −1
- **Draw:** 0

## 4. Minimax Algorithm
Minimax recursively evaluates game states by assuming both players play optimally.
- The **maximizer** (AI) chooses moves to maximize utility.
- The **minimizer** (human) chooses moves to minimize utility.

### 4.1 Alpha–Beta Pruning (Optional Enhancement)
Alpha–beta pruning is included to reduce the number of evaluated nodes without changing the final decision. This accelerates search by pruning branches that cannot affect the final outcome.

### 4.2 Performance Metrics
The agent counts the number of expanded nodes per AI move. This provides a simple measure of search effort and allows comparison between plain Minimax and alpha–beta pruning.

## 5. Human–Agent Interaction
The system includes a command‑line interface that:
- Prompts the user to choose symbol (X/O).
- Allows the user to choose who starts.
- Validates input and rejects invalid moves.
- Displays the board after each move.
- Announces win, loss, or draw.

## 6. Design Choices and Challenges
- **Tic‑Tac‑Toe** was selected to ensure clarity of Minimax correctness and ease of verification.
- **Deterministic policy** for tie‑breaking: when multiple moves have the same utility, the agent chooses the smallest index (deterministic and testable).
- **Alpha–beta pruning** was enabled by default to reduce unnecessary expansions.
- **Validation** required careful handling of terminal checks and input constraints.

## 7. Results
With optimal play, the agent does not lose. In many cases it wins if the human makes a sub‑optimal move. The implementation satisfies all technical requirements:
- Formal state, actions, terminal tests, and utility are defined.
- Minimax is correctly implemented with max/min recursion.
- Human interaction is functional and robust.
- End‑game detection and reporting are correct.

## 8. Conclusion
This assignment demonstrates how adversarial reasoning can be implemented in practice using Minimax. The final agent is correct, optimal under perfect play, and interactive for a human user. Optional enhancements (alpha–beta pruning, move metrics, user choice of starting player) were included to improve performance and usability.

---

**Files Provided:**
- `src/game.py`, `src/minimax.py`, `src/cli.py`
- `tests/test_minimax.py`
- `README.md`
