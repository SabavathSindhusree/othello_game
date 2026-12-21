from board import (
    BLACK,
    WHITE,
    EMPTY,
    BOARD_SIZE,
    DIRECTIONS,
    is_valid_position
)

def opponent(player):
    if player == BLACK:
        return WHITE
    elif player == WHITE:
        return BLACK
    else:
        raise ValueError("Invalid player")

def get_flips(board, row, col, player):

    if not is_valid_position(row, col):
        return []

    if board[row][col] != EMPTY:
        return []

    other = opponent(player)
    flips = []

    for dr, dc in DIRECTIONS:

        captured = []

        r = row + dr
        c = col + dc

        while (
            is_valid_position(r, c)
            and board[r][c] == other
        ):
            captured.append((r, c))

            r += dr
            c += dc

        if (
            captured
            and is_valid_position(r, c)
            and board[r][c] == player
        ):
            flips.extend(captured)

    return flips

def is_legal_move(board, row, col, player):
    return len(get_flips(board, row, col, player)) > 0

def legal_moves(board, player):
    moves = []

    for row in range(BOARD_SIZE):
        for col in range(BOARD_SIZE):

            if is_legal_move(board, row, col, player):
                moves.append((row, col))

    return moves


def make_move(board, row, col, player):
    flips = get_flips(board, row, col, player)

    if not flips:
        return False

    board[row][col] = player

    for r, c in flips:
        board[r][c] = player

    return True

def any_legal_move(board, player):

    for row in range(BOARD_SIZE):
        for col in range(BOARD_SIZE):

            if is_legal_move(board, row, col, player):
                return True

    return False

def next_player(board, player):
    other = opponent(player)

    if any_legal_move(board, other):
        return other

    elif any_legal_move(board, player):
        return player

    else:
        return None

def is_game_over(board):
    return (
        not any_legal_move(board, BLACK)
        and not any_legal_move(board, WHITE)
    )


if __name__ == "__main__":

    from board import initial_board, print_board

    board = initial_board()

    print("Initial board:")
    print_board(board)

    print("\nLegal moves for Black:")
    print(legal_moves(board, BLACK))

    print("\nLegal moves for White:")
    print(legal_moves(board, WHITE))

    print("\nTrying an invalid move:")
    print(make_move(board, 0, 0, BLACK))

    print("\nMaking a valid move:")
    print(make_move(board, 2, 4, BLACK))

    print("\nUpdated board:")
    print_board(board)