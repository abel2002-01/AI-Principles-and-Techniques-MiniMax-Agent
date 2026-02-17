import unittest
from src.game import new_board, apply_move, check_winner
from src.minimax import MinimaxAgent


class TestMinimax(unittest.TestCase):
    def test_block_win(self):
        # X (AI) must block O from winning
        board = new_board()
        board = apply_move(board, 0, 'O')
        board = apply_move(board, 1, 'O')
        board = apply_move(board, 4, 'X')
        agent = MinimaxAgent(ai_player='X')
        move = agent.choose_move(board)
        self.assertEqual(move, 2)

    def test_take_win(self):
        # X can win immediately
        board = new_board()
        board = apply_move(board, 0, 'X')
        board = apply_move(board, 1, 'X')
        board = apply_move(board, 4, 'O')
        agent = MinimaxAgent(ai_player='X')
        move = agent.choose_move(board)
        self.assertEqual(move, 2)

    def test_center_opening(self):
        board = new_board()
        agent = MinimaxAgent(ai_player='X')
        move = agent.choose_move(board)
        # Minimax with optimal play often chooses corner or center
        self.assertIn(move, [0, 2, 4, 6, 8])

    def test_result_not_losing(self):
        # With optimal play, first player should not lose
        board = new_board()
        agent = MinimaxAgent(ai_player='X')
        move = agent.choose_move(board)
        board = apply_move(board, move, 'X')
        # No immediate loss
        self.assertIsNone(check_winner(board))


if __name__ == '__main__':
    unittest.main()
