import unittest

from benchmark import simulate_game, run_benchmark
from ai import random_strategy, greedy_strategy
from board import BLACK, WHITE


class TestBenchmark(unittest.TestCase):

    def test_simulation_winner(self):

        winner, black, white, _, _, _, _ = simulate_game(
            random_strategy, greedy_strategy
        )

        if black > white:
            self.assertEqual(winner, BLACK)
        elif white > black:
            self.assertEqual(winner, WHITE)
        else:
            self.assertIsNone(winner)

    def test_final_score(self):

        _, black, white, _, _, _, _ = simulate_game(
            random_strategy, greedy_strategy
        )

        self.assertGreaterEqual(black, 0)
        self.assertGreaterEqual(white, 0)
        self.assertLessEqual(black + white, 64)

    def test_move_count(self):

        _, black, white, _, _, black_moves, white_moves = simulate_game(
            random_strategy, greedy_strategy
        )

        self.assertEqual(
            black_moves + white_moves,
            black + white - 4
        )

    def test_decision_time(self):

        _, _, _, black_time, white_time, _, _ = simulate_game(
            random_strategy, greedy_strategy
        )

        self.assertGreaterEqual(black_time, 0)
        self.assertGreaterEqual(white_time, 0)

    def test_invalid_game_count(self):

        with self.assertRaises(ValueError):
            run_benchmark(0)

        with self.assertRaises(ValueError):
            run_benchmark(-5)


if __name__ == "__main__":
    unittest.main()