import random
from time import perf_counter
from functools import partial

from board import BLACK, WHITE, initial_board

from rules import make_move, next_player

from score import score, get_winner

from ai import random_strategy, greedy_strategy,minimax_strategy

def simulate_game(black_strategy, white_strategy):

    board = initial_board()
    player = BLACK

    black_time = 0.0
    white_time = 0.0

    black_moves = 0
    white_moves = 0

    while player is not None:

        if player == BLACK:
            strategy = black_strategy
        else:
            strategy = white_strategy

        board_copy = [row.copy() for row in board]

        start = perf_counter()

        row, col = strategy(board_copy, player)

        end = perf_counter()

        elapsed_time = end - start

        if not make_move(board, row, col, player):
            raise ValueError("Computer selected an invalid move")

        if player == BLACK:
            black_time += elapsed_time
            black_moves += 1
        else:
            white_time += elapsed_time
            white_moves += 1

        player = next_player(board, player)

    black_count, white_count = score(board)

    winner = get_winner(board)

    return (
        winner,
        black_count,
        white_count,
        black_time,
        white_time,
        black_moves,
        white_moves
    )
def run_benchmark(
    strategy1,
    strategy2,
    name1,
    name2,
    total_games=10,
    seed=42
):

    if total_games <= 0:
        raise ValueError("Number of games must be positive")

    random.seed(seed)

    wins = [0, 0]
    draws = 0

    total_time = [0.0, 0.0]
    total_moves = [0, 0]

    names = [name1, name2]
    strategies = [strategy1, strategy2]

    for game_number in range(total_games):

        if game_number % 2 == 0:
            black_index = 0
            white_index = 1
        else:
            black_index = 1
            white_index = 0

        black_strategy = strategies[black_index]
        white_strategy = strategies[white_index]

        (
            winner,
            black_count,
            white_count,
            black_time,
            white_time,
            black_moves,
            white_moves
        ) = simulate_game(black_strategy, white_strategy)

        total_time[black_index] += black_time
        total_time[white_index] += white_time

        total_moves[black_index] += black_moves
        total_moves[white_index] += white_moves

        if winner == BLACK:
            wins[black_index] += 1

        elif winner == WHITE:
            wins[white_index] += 1

        else:
            draws += 1

    print("\nBenchmark Results")
    print("-------------------------")

    print("Total games:", total_games)
    print("Random seed:", seed)

    results = {
        "total_games": total_games,
        "seed": seed,
        "draws": draws,
        "strategies": []
    }

    for i in range(2):

        win_rate = (wins[i] / total_games) * 100

        if total_moves[i] > 0:
            avg_time = (total_time[i] / total_moves[i]) * 1000
        else:
            avg_time = 0.0

        print(f"\n{names[i]}")
        print("Wins:", wins[i])
        print(f"Win rate: {win_rate:.2f}%")
        print("Total moves:", total_moves[i])
        print(f"Total decision time: {total_time[i]:.4f} s")
        print(f"Average decision time: {avg_time:.4f} ms")

        results["strategies"].append({
            "name": names[i],
            "wins": wins[i],
            "win_rate": win_rate,
            "total_moves": total_moves[i],
            "total_time": total_time[i],
            "average_time_ms": avg_time
        })

    print("\nDraws:", draws)
    print(f"Draw rate: {(draws / total_games) * 100:.2f}%")

    return results




if __name__ == "__main__":

    run_benchmark(
        random_strategy,
        greedy_strategy,
        "Random",
        "Greedy",
        total_games=100,
        seed=42
    )

    run_benchmark(
        greedy_strategy,
        partial(minimax_strategy, depth=2),
        "Greedy",
        "Minimax (Depth 2)",
        total_games=2,
        seed=42
    )