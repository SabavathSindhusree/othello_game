from board import BLACK, WHITE


def score(board):
    black_count = 0
    white_count = 0

    for row in board:
        for cell in row:
            if cell == BLACK:
                black_count += 1
            elif cell == WHITE:
                white_count += 1

    return black_count, white_count


def score_diff(player, board):
    black_count, white_count = score(board)

    if player == BLACK:
        return black_count - white_count

    elif player == WHITE:
        return white_count - black_count

    else:
        raise ValueError("Invalid player")



def get_winner(board):
    black_count, white_count = score(board)

    if black_count > white_count:
        return BLACK

    elif white_count > black_count:
        return WHITE

    else:
        return None

if __name__ == "__main__":
    from board import initial_board, print_board
    from rules import (
        make_move,
        next_player,
        is_game_over
    )

    board = initial_board()

    print("Initial score:", score(board))

    make_move(board, 2, 4, BLACK)

    print("\nUpdated board:")
    print_board(board)

    print("\nUpdated score:", score(board))
    print("Black score difference:", score_diff(BLACK, board))
    print("White score difference:", score_diff(WHITE, board))

    print("Next player:", next_player(board, BLACK))
    print("Game over:", is_game_over(board))

    # Test a finished game
    final_board = [[BLACK for _ in range(8)] for _ in range(8)]

    print("\nFinal board score:", score(final_board))
    print("Game over:", is_game_over(final_board))
    print("Winner:", get_winner(final_board))
    print("Next player:", next_player(final_board, BLACK))