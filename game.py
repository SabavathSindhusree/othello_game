from functools import partial

from ai import (
    random_strategy,
    greedy_strategy,
    minimax_strategy
)



from board import BLACK, WHITE, initial_board, print_board


from rules import (
    opponent,
    legal_moves,
    make_move,
    next_player
)

from score import score, get_winner

def human_strategy(board, player):

    moves = legal_moves(board, player)

    print("Available moves:", moves)

    while True:
        try:
            row, col = map(
                int, input("Enter row and column: ").split()
            )

            if (row, col) in moves:
                return row, col

            print("Invalid move. Try again.")

        except ValueError:
            print("Enter two integers separated by a space.")



def select_strategy(player_name):

    print(f"\nSelect {player_name} player:")

    print("1. Human")
    print("2. Computer (Random)")
    print("3. Computer (Greedy)")
    print("4. Computer (Randomised Greedy)")
    print("5. Computer (Minimax)")

    while True:

        choice = input("Enter your choice: ")

        if choice == "1":
            return human_strategy, "Human"

        elif choice == "2":
            return random_strategy, "Random"

        elif choice == "3":
            return greedy_strategy, "Greedy"

        elif choice == "4":

            strategy = partial(
                greedy_strategy,
                random_tiebreak=True
            )

            return strategy, "Randomised Greedy"

        elif choice == "5":

            while True:

                try:
                    depth = int(
                        input("Enter search depth (1-4): ")
                    )

                    if 1 <= depth <= 4:

                        strategy = partial(
                            minimax_strategy,
                            depth=depth
                        )

                        return strategy, f"Minimax (Depth {depth})"

                    print("Depth must be between 1 and 4.")

                except ValueError:
                    print("Enter a valid integer.")

        else:
            print("Invalid choice. Try again.")


def play(black_strategy, white_strategy):

    board = initial_board()
    player = BLACK

    while player is not None:

        print()
        print_board(board)

        black_count, white_count = score(board)

        print(f"\nBlack: {black_count} | White: {white_count}")

        if player == BLACK:
            print("\nBlack's turn")
            strategy = black_strategy
        else:
            print("\nWhite's turn")
            strategy = white_strategy

        board_copy = [row.copy() for row in board]

        row, col = strategy(board_copy, player)
        print(f"{player} selected move: ({row}, {col})")

        if not make_move(board, row, col, player):
            print("Invalid move. Try again.")
            continue

        following_player = next_player(board, player)

        if following_player == player:
            print(f"\n{opponent(player)} has no legal moves.")
            print(f"{player} plays again.")

        player = following_player

    print("\nGame Over!")
    print_board(board)

    black_count, white_count = score(board)

    print(f"\nFinal score - Black: {black_count}, White: {white_count}")

    winner = get_winner(board)

    if winner == BLACK:
        print("Black wins!")
    elif winner == WHITE:
        print("White wins!")
    else:
        print("It's a draw!")


if __name__ == "__main__":

    print("Welcome to Othello!")

    black_strategy, black_name = select_strategy("Black")

    white_strategy, white_name = select_strategy("White")

    print("\nSelected Match")
    print("-------------------------")
    print(f"Black: {black_name}")
    print(f"White: {white_name}")

    play(black_strategy, white_strategy)