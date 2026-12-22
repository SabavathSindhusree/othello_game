from ai import random_strategy, greedy_strategy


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
    print()

    print("1. Human vs Human")
    print("2. Human vs Computer (Random)")
    print("3. Human vs Computer (Greedy)")
    print("4. Computer (Random) vs Computer (Random)")
    print("5. Computer (Random) vs Computer (Greedy)")
    print("6. Computer (Greedy) vs Computer (Greedy)")
    print()

    while True:

        choice = input("Select game mode: ")

        if choice == "1":
            play(human_strategy, human_strategy)
            break

        elif choice == "2":
            play(human_strategy, random_strategy)
            break

        elif choice == "3":
            play(human_strategy, greedy_strategy)
            break

        elif choice == "4":
            play(random_strategy, random_strategy)
            break

        elif choice == "5":
            play(random_strategy, greedy_strategy)
            break

        elif choice == "6":
            play(greedy_strategy, greedy_strategy)
            break

        else:
            print("Invalid choice. Try again.")