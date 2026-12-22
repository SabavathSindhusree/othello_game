import random
from time import perf_counter

from board import BLACK, WHITE, initial_board

from rules import make_move, next_player

from score import score, get_winner

from ai import random_strategy, greedy_strategy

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
def run_benchmark(total_games, seed=42):

    if total_games <= 0:
        raise ValueError("Number of games must be positive")

    random.seed(seed)

    random_wins = 0
    greedy_wins = 0
    draws = 0

    random_time = 0.0
    greedy_time = 0.0

    random_moves = 0
    greedy_moves = 0

    for game_number in range(total_games):

        if game_number % 2 == 0:
            black_strategy = random_strategy
            white_strategy = greedy_strategy
        else:
            black_strategy = greedy_strategy
            white_strategy = random_strategy

        (
            winner,
            black_count,
            white_count,
            black_time,
            white_time,
            black_moves,
            white_moves
        ) = simulate_game(
            black_strategy,
            white_strategy
        )

        if black_strategy == random_strategy:

            random_time += black_time
            random_moves += black_moves

            greedy_time += white_time
            greedy_moves += white_moves

        else:

            greedy_time += black_time
            greedy_moves += black_moves

            random_time += white_time
            random_moves += white_moves

        if winner is None:
            draws += 1

        else:

            if winner == BLACK:
                winning_strategy = black_strategy
            else:
                winning_strategy = white_strategy

            if winning_strategy == random_strategy:
                random_wins += 1
            else:
                greedy_wins += 1

    print("\nBenchmark Results")
    print("-------------------------")
    print("Total games:", total_games)
    print("Random seed:", seed)
    print("Random wins:", random_wins)
    print("Greedy wins:", greedy_wins)
    print("Draws:", draws)

    random_win_rate = (random_wins / total_games) * 100
    greedy_win_rate = (greedy_wins / total_games) * 100
    draw_rate = (draws / total_games) * 100

    print(f"\nRandom win rate: {random_win_rate:.2f}%")
    print(f"Greedy win rate: {greedy_win_rate:.2f}%")
    print(f"Draw rate: {draw_rate:.2f}%")

    random_avg_time = (random_time / random_moves) * 1000
    greedy_avg_time = (greedy_time / greedy_moves) * 1000

    print("\nPerformance Analysis")
    print("-------------------------")

    print("Random total moves:", random_moves)
    print("Greedy total moves:", greedy_moves)

    print(f"Random total decision time: {random_time:.4f} s")
    print(f"Greedy total decision time: {greedy_time:.4f} s")

    print(f"Random average decision time: {random_avg_time:.4f} ms")
    print(f"Greedy average decision time: {greedy_avg_time:.4f} ms")

def compare_greedy_tiebreak(total_games=100, seed=42):

    random.seed(seed)

    def randomised_greedy(board, player):
        return greedy_strategy(
            board, player, random_tiebreak=True
        )

    black_wins = 0
    white_wins = 0
    draws = 0

    for _ in range(total_games):

        winner, _, _, _, _, _, _ = simulate_game(
            randomised_greedy,
            randomised_greedy
        )

        if winner == BLACK:
            black_wins += 1

        elif winner == WHITE:
            white_wins += 1

        else:
            draws += 1

    print("\nRandomised Greedy vs Randomised Greedy")
    print("--------------------------------------")
    print("Total games:", total_games)
    print("Black wins:", black_wins)
    print("White wins:", white_wins)
    print("Draws:", draws)


if __name__ == "__main__":

    run_benchmark(100, seed=42)

    compare_greedy_tiebreak(100, seed=42)