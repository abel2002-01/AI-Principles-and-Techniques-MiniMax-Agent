"""Tic-Tac-Toe game representation."""
from typing import List, Optional, Tuple

Board = List[str]

WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
]


def new_board() -> Board:
    return [" "] * 9


def available_actions(board: Board) -> List[int]:
    return [i for i, v in enumerate(board) if v == " "]


def apply_move(board: Board, idx: int, player: str) -> Board:
    if board[idx] != " ":
        raise ValueError("Invalid move")
    new_b = board.copy()
    new_b[idx] = player
    return new_b


def check_winner(board: Board) -> Optional[str]:
    for a, b, c in WIN_LINES:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    return None


def is_draw(board: Board) -> bool:
    return check_winner(board) is None and all(v != " " for v in board)


def terminal_state(board: Board) -> bool:
    return check_winner(board) is not None or is_draw(board)


def utility(board: Board, ai_player: str) -> int:
    winner = check_winner(board)
    if winner is None:
        return 0
    return 1 if winner == ai_player else -1


def render(board: Board) -> str:
    def cell(i: int) -> str:
        return board[i] if board[i] != " " else str(i + 1)

    rows = [
        f" {cell(0)} | {cell(1)} | {cell(2)} ",
        f" {cell(3)} | {cell(4)} | {cell(5)} ",
        f" {cell(6)} | {cell(7)} | {cell(8)} ",
    ]
    return "\n---+---+---\n".join(rows)


def parse_human_move(text: str) -> Optional[int]:
    text = text.strip()
    if not text.isdigit():
        return None
    n = int(text)
    if 1 <= n <= 9:
        return n - 1
    return None


def best_move_tiebreak(moves: List[Tuple[int, int]]) -> int:
    """Pick best move with simple preference: center, corners, edges."""
    order = [4, 0, 2, 6, 8, 1, 3, 5, 7]
    best_score = max(score for _, score in moves)
    candidates = [m for m, s in moves if s == best_score]
    for idx in order:
        if idx in candidates:
            return idx
    return candidates[0]
