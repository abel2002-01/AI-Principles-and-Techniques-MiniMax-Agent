"""Minimax (with optional alpha-beta pruning) for Tic-Tac-Toe."""
from typing import Tuple
from .game import available_actions, apply_move, terminal_state, utility


class MinimaxAgent:
    def __init__(self, ai_player: str = "X", use_alpha_beta: bool = True):
        if ai_player not in ("X", "O"):
            raise ValueError("ai_player must be 'X' or 'O'")
        self.ai_player = ai_player
        self.use_alpha_beta = use_alpha_beta
        self.nodes_expanded = 0

    def choose_move(self, board):
        self.nodes_expanded = 0
        best_score = float("-inf")
        best_moves = []
        for move in available_actions(board):
            next_b = apply_move(board, move, self.ai_player)
            score = self._min_value(next_b, self._opponent(self.ai_player), float("-inf"), float("inf"))
            if score > best_score:
                best_score = score
                best_moves = [move]
            elif score == best_score:
                best_moves.append(move)
        # deterministic choice: smallest index
        return min(best_moves) if best_moves else None

    def _min_value(self, board, player, alpha, beta) -> int:
        self.nodes_expanded += 1
        if terminal_state(board):
            return utility(board, self.ai_player)
        value = float("inf")
        for move in available_actions(board):
            next_b = apply_move(board, move, player)
            value = min(value, self._max_value(next_b, self._opponent(player), alpha, beta))
            if self.use_alpha_beta:
                if value <= alpha:
                    return value
                beta = min(beta, value)
        return value

    def _max_value(self, board, player, alpha, beta) -> int:
        self.nodes_expanded += 1
        if terminal_state(board):
            return utility(board, self.ai_player)
        value = float("-inf")
        for move in available_actions(board):
            next_b = apply_move(board, move, player)
            value = max(value, self._min_value(next_b, self._opponent(player), alpha, beta))
            if self.use_alpha_beta:
                if value >= beta:
                    return value
                alpha = max(alpha, value)
        return value

    @staticmethod
    def _opponent(player: str) -> str:
        return "O" if player == "X" else "X"
