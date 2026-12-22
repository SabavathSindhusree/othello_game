import unittest

from benchmark import simulate_game, run_benchmark
from ai import random_strategy, greedy_strategy,minimax_strategy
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

        for count in (0, -5):

            with self.assertRaises(ValueError):

                run_benchmark(
                    random_strategy,
                    greedy_strategy,
                    "Random",
                    "Greedy",
                    total_games=count
            )
    def test_total_results(self):

        results = run_benchmark(
            random_strategy,
            greedy_strategy,
            "Random",
            "Greedy",
            total_games=4
    )

        wins1 = results["strategies"][0]["wins"]
        wins2 = results["strategies"][1]["wins"]
        draws = results["draws"]

        self.assertEqual(wins1 + wins2 + draws, 4)
    def test_win_rates(self):

        results = run_benchmark(
            random_strategy,
            greedy_strategy,
            "Random",
            "Greedy",
            total_games=4
    )

        for strategy in results["strategies"]:

            expected_rate = (
                strategy["wins"] / results["total_games"]
            ) * 100

            self.assertAlmostEqual(
                strategy["win_rate"],
                expected_rate
        )


    def test_reproducibility(self):

        results1 = run_benchmark(
            random_strategy,
            greedy_strategy,
            "Random",
            "Greedy",
            total_games=4,
            seed=42
    )

        results2 = run_benchmark(
            random_strategy,
            greedy_strategy,
            "Random",
            "Greedy",
            total_games=4,
            seed=42
        )

        self.assertEqual(
            results1["draws"],
            results2["draws"]
    )

        for i in range(2):

            self.assertEqual(
                results1["strategies"][i]["wins"],
                results2["strategies"][i]["wins"]
        )

            self.assertEqual(
                results1["strategies"][i]["total_moves"],
                results2["strategies"][i]["total_moves"]
        )
    def test_minimax_benchmark(self):

        results = run_benchmark(
            greedy_strategy,
            minimax_strategy,
            "Greedy",
            "Minimax",
            total_games=2
    )

        self.assertEqual(results["total_games"], 2)

        self.assertEqual(
            results["strategies"][1]["name"],
            "Minimax"
    )

        self.assertGreater(
            results["strategies"][1]["total_moves"],
            0
    )
if __name__ == "__main__":
    unittest.main()