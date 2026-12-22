import unittest

from board import BLACK, WHITE, EMPTY, initial_board
from rules import legal_moves
from ai import (
    greedy_strategy,
    evaluate_board,
    minimax,
    minimax_strategy
)


class TestMinimax(unittest.TestCase):

    def setUp(self):
        self.board = initial_board()

    def test_legal_move(self):
        for player in (BLACK, WHITE):
            for depth in range(1, 4):
                move = minimax_strategy(
                    self.board, player, depth
                )

                self.assertIn(
                    move, legal_moves(self.board, player)
                )

    def test_board_unchanged(self):
        original_board = [
            row.copy() for row in self.board
        ]

        minimax_strategy(self.board, BLACK, depth=3)

        self.assertEqual(self.board, original_board)

    def test_no_legal_moves(self):
        board = [[BLACK for _ in range(8)]
                 for _ in range(8)]

        self.assertIsNone(
            minimax_strategy(board, WHITE)
        )

    def test_invalid_depth(self):
        for depth in (0, -1):
            with self.assertRaises(ValueError):
                minimax_strategy(
                    self.board, BLACK, depth
                )

    def test_depth_one_matches_greedy(self):
        for player in (BLACK, WHITE):
            self.assertEqual(
                minimax_strategy(self.board, player, depth=1),
                greedy_strategy(self.board, player)
            )

    def test_non_terminal_evaluation(self):
        self.assertEqual(
            evaluate_board(self.board, BLACK), 0
        )

    def test_terminal_win(self):
        board = [[BLACK for _ in range(8)]
                 for _ in range(8)]

        self.assertEqual(
            minimax(board, BLACK, BLACK, depth=0),
            1064
        )

    def test_terminal_loss(self):
        board = [[WHITE for _ in range(8)]
                 for _ in range(8)]

        self.assertEqual(
            minimax(board, BLACK, BLACK, depth=0),
            -1064
        )

    def test_terminal_draw(self):
        board = (
            [[BLACK] * 8 for _ in range(4)] +
            [[WHITE] * 8 for _ in range(4)]
        )

        self.assertEqual(
            minimax(board, BLACK, BLACK, depth=2),
            0
        )

    def test_pass_turn(self):
        board = [[BLACK for _ in range(8)]
                 for _ in range(8)]

        board[0][0] = EMPTY
        board[0][1] = WHITE

        self.assertEqual(
            minimax(board, WHITE, BLACK, depth=1),
            1064
        )

    def test_lookahead_decision(self):
        board = [
            list("..WB...."),
            list(".WWWWWB."),
            list("...BWB.."),
            list("..BWB..."),
            list("...BB..."),
            list("..B....."),
            list("........"),
            list("........")
        ]

        self.assertEqual(
            greedy_strategy(board, WHITE),
            (3, 5)
        )

        self.assertEqual(
            minimax_strategy(board, WHITE, depth=2),
            (1, 7)
        )


if __name__ == "__main__":
    unittest.main()