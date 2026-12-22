from ai import random_strategy, greedy_strategy
import unittest

from board import (
    BLACK,
    WHITE,
    EMPTY,
    BOARD_SIZE,
    initial_board,
    is_valid_position
)

from rules import (
    opponent,
    get_flips,
    is_legal_move,
    legal_moves,
    make_move,
    any_legal_move,
    next_player,
    is_game_over
)

from score import score, score_diff, get_winner




class TestEngine(unittest.TestCase):

    def setUp(self):
        self.board = initial_board()

    # 1. Board initialization
    def test_initial_board(self):
        self.assertEqual(len(self.board), 8)

        for row in self.board:
            self.assertEqual(len(row), 8)

        self.assertEqual(score(self.board), (2, 2))

    # 2. Boundary checking
    def test_boundaries(self):
        self.assertTrue(is_valid_position(0, 0))
        self.assertTrue(is_valid_position(7, 7))

        self.assertFalse(is_valid_position(-1, 0))
        self.assertFalse(is_valid_position(8, 0))
        self.assertFalse(is_valid_position(0, -1))
        self.assertFalse(is_valid_position(0, 8))

    # 3. Opponent detection
    def test_opponent(self):
        self.assertEqual(opponent(BLACK), WHITE)
        self.assertEqual(opponent(WHITE), BLACK)

    # 4. Initial legal moves
    def test_initial_legal_moves(self):
        expected = [
            (2, 4),
            (3, 5),
            (4, 2),
            (5, 3)
        ]

        self.assertCountEqual(
            legal_moves(self.board, BLACK),
            expected
        )

    # 5. Valid move
    def test_valid_move(self):
        result = make_move(self.board, 2, 4, BLACK)

        self.assertTrue(result)
        self.assertEqual(self.board[2][4], BLACK)
        self.assertEqual(self.board[3][4], BLACK)
        self.assertEqual(score(self.board), (4, 1))

    # 6. Invalid move
    def test_invalid_move(self):
        original = [row.copy() for row in self.board]

        result = make_move(self.board, 0, 0, BLACK)

        self.assertFalse(result)
        self.assertEqual(self.board, original)

    # 7. Corner capture
    def test_corner_capture(self):
        board = [
            [EMPTY for _ in range(BOARD_SIZE)]
            for _ in range(BOARD_SIZE)
        ]

        board[0][1] = WHITE
        board[0][2] = BLACK

        self.assertTrue(make_move(board, 0, 0, BLACK))
        self.assertEqual(board[0][0], BLACK)
        self.assertEqual(board[0][1], BLACK)

    # 8. Multiple-direction capture
    def test_multiple_direction_capture(self):
        board = [
            [EMPTY for _ in range(BOARD_SIZE)]
            for _ in range(BOARD_SIZE)
        ]

        board[2][3] = WHITE
        board[1][3] = BLACK

        board[4][3] = WHITE
        board[5][3] = BLACK

        board[3][2] = WHITE
        board[3][1] = BLACK

        board[3][4] = WHITE
        board[3][5] = BLACK

        expected = [
            (2, 3),
            (4, 3),
            (3, 2),
            (3, 4)
        ]

        self.assertCountEqual(
            get_flips(board, 3, 3, BLACK),
            expected
        )

        self.assertTrue(make_move(board, 3, 3, BLACK))
        self.assertEqual(score(board), (9, 0))

    # 9. Automatic turn passing
    def test_turn_passing(self):
        board = [
            [BLACK for _ in range(BOARD_SIZE)]
            for _ in range(BOARD_SIZE)
        ]

        board[0][0] = EMPTY
        board[0][1] = WHITE

        self.assertFalse(any_legal_move(board, WHITE))
        self.assertTrue(any_legal_move(board, BLACK))

        self.assertEqual(next_player(board, BLACK), BLACK)
        self.assertFalse(is_game_over(board))

    # 10. Game-over detection
    def test_game_over(self):
        board = [
            [BLACK for _ in range(BOARD_SIZE)]
            for _ in range(BOARD_SIZE)
        ]

        self.assertTrue(is_game_over(board))
        self.assertIsNone(next_player(board, BLACK))
        self.assertEqual(get_winner(board), BLACK)

    # 11. Game over with empty cells
    def test_game_over_with_empty_cells(self):
        board = [
            [BLACK for _ in range(BOARD_SIZE)]
            for _ in range(BOARD_SIZE)
        ]

        board[0][0] = EMPTY

        self.assertTrue(is_game_over(board))
        self.assertEqual(score(board), (63, 0))

    # 12. Draw
    def test_draw(self):
        board = [
            [BLACK for _ in range(BOARD_SIZE)]
            for _ in range(4)
        ] + [
            [WHITE for _ in range(BOARD_SIZE)]
            for _ in range(4)
        ]

        self.assertTrue(is_game_over(board))
        self.assertEqual(score(board), (32, 32))
        self.assertIsNone(get_winner(board))

    # 13. Score difference
    def test_score_difference(self):
        make_move(self.board, 2, 4, BLACK)

        self.assertEqual(score_diff(BLACK, self.board), 3)
        self.assertEqual(score_diff(WHITE, self.board), -3)

    # 14. Random strategy selects legal moves
    def test_random_strategy_legal_move(self):
        moves = legal_moves(self.board, BLACK)

        for _ in range(20):
            selected = random_strategy(self.board, BLACK)
            self.assertIn(selected, moves)

    # 15. Random strategy with no available moves
    def test_random_strategy_no_moves(self):
        board = [
            [BLACK for _ in range(BOARD_SIZE)]
            for _ in range(BOARD_SIZE)
        ]

        self.assertIsNone(random_strategy(board, WHITE))

    # 16. Random strategy does not modify board
    def test_random_strategy_board_unchanged(self):
        original = [row.copy() for row in self.board]

        random_strategy(self.board, BLACK)

        self.assertEqual(self.board, original)

    # 17. Greedy selects a legal move
    def test_greedy_strategy_legal_move(self):
        moves = legal_moves(self.board, BLACK)

        selected = greedy_strategy(self.board, BLACK)

        self.assertIn(selected, moves)

    # 18. Greedy selects the maximum capture
    def test_greedy_maximum_capture(self):
        board = [
            [EMPTY for _ in range(BOARD_SIZE)]
            for _ in range(BOARD_SIZE)
        ]

        board[0][1] = WHITE
        board[0][2] = BLACK

        board[4][1] = WHITE
        board[4][2] = WHITE
        board[4][3] = WHITE
        board[4][4] = BLACK

        self.assertEqual(
            greedy_strategy(board, BLACK),
            (4, 0)
        )

    # 19. Greedy handles unavailable moves
    def test_greedy_strategy_no_moves(self):
        board = [
            [BLACK for _ in range(BOARD_SIZE)]
            for _ in range(BOARD_SIZE)
        ]

        self.assertIsNone(
            greedy_strategy(board, WHITE)
        )

    # 20. Greedy does not modify the board
    def test_greedy_strategy_board_unchanged(self):
        original = [row.copy() for row in self.board]

        greedy_strategy(self.board, BLACK)

        self.assertEqual(self.board, original)

    def test_greedy_default_tiebreak(self):

        self.assertEqual(
            greedy_strategy(self.board, BLACK),
            (2, 4)
        )
    def test_randomised_greedy_maximum_capture(self):

        board = [[EMPTY for _ in range(8)] for _ in range(8)]

        board[0][1] = WHITE
        board[0][2] = WHITE
        board[0][3] = BLACK

        board[4][1] = WHITE
        board[4][2] = WHITE
        board[4][3] = BLACK

        board[7][1] = WHITE
        board[7][2] = BLACK

        expected_moves = [(0, 0), (4, 0)]

        for _ in range(20):

            move = greedy_strategy(
                board, BLACK, random_tiebreak=True
            )

            self.assertIn(move, expected_moves)
    def test_randomised_greedy_no_moves(self):

        board = [[BLACK for _ in range(8)] for _ in range(8)]

        self.assertIsNone(
            greedy_strategy(
                board, WHITE, random_tiebreak=True
            )
        )
    def test_randomised_greedy_board_unchanged(self):

        original_board = [row.copy() for row in self.board]

        greedy_strategy(
            self.board, BLACK, random_tiebreak=True
        )

        self.assertEqual(self.board, original_board)
    


if __name__ == "__main__":
    unittest.main()