"""CLI for Tic-Tac-Toe Minimax agent."""
import sys
from .game import new_board, render, parse_human_move, apply_move, check_winner, is_draw, available_actions
from .minimax import MinimaxAgent


def prompt_player() -> str:
    while True:
        choice = input("Choose your symbol (X/O): ").strip().upper()
        if choice in ("X", "O"):
            return choice
        print("Invalid choice. Enter X or O.")


def prompt_first() -> str:
    while True:
        choice = input("Who starts? (H)uman or (A)I: ").strip().upper()
        if choice in ("H", "A"):
            return choice
        print("Invalid choice. Enter H or A.")


def main():
    print("Tic-Tac-Toe (Minimax Agent)")
    human = prompt_player()
    ai = "O" if human == "X" else "X"
    first = prompt_first()
    agent = MinimaxAgent(ai_player=ai, use_alpha_beta=True)

    board = new_board()
    turn = "H" if first == "H" else "A"

    while True:
        print("\n" + render(board))
        if check_winner(board) or is_draw(board):
            break

        if turn == "H":
            move = None
            while move is None:
                text = input("Enter move (1-9): ")
                idx = parse_human_move(text)
                if idx is None or idx not in available_actions(board):
                    print("Invalid move. Try again.")
                    continue
                move = idx
            board = apply_move(board, move, human)
            turn = "A"
        else:
            move = agent.choose_move(board)
            board = apply_move(board, move, ai)
            print(f"AI plays: {move + 1} (nodes expanded: {agent.nodes_expanded})")
            turn = "H"

        if check_winner(board) or is_draw(board):
            break

    print("\n" + render(board))
    winner = check_winner(board)
    if winner == human:
        print("You win!")
    elif winner == ai:
        print("AI wins!")
    else:
        print("Draw.")


if __name__ == "__main__":
    sys.exit(main())
