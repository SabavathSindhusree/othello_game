import random

from rules import legal_moves, get_flips, make_move, opponent

from score import score_diff


def random_strategy(board, player):

    moves = legal_moves(board, player)

    if not moves:
        return None

    return random.choice(moves)


def greedy_strategy(board, player, random_tiebreak=False):

    moves = legal_moves(board, player)

    if not moves:
        return None

    best_moves = []
    max_flips = -1

    for row, col in moves:

        flips = get_flips(board, row, col, player)
        flip_count = len(flips)

        if flip_count > max_flips:

            max_flips = flip_count
            best_moves = [(row, col)]

        elif flip_count == max_flips:

            best_moves.append((row, col))

    if random_tiebreak:
        return random.choice(best_moves)

    return best_moves[0]

def evaluate_board(board, player, terminal=False):

    difference = score_diff(player, board)

    if terminal:

        if difference > 0:
            return 1000 + difference

        elif difference < 0:
            return -1000 + difference

        else:
            return 0

    return difference


def minimax(board, current_player, root_player, depth):

    moves = legal_moves(board, current_player)

    if not moves:

        other_player = opponent(current_player)

        if not legal_moves(board, other_player):

            return evaluate_board(
                board, root_player, terminal=True
            )

        return minimax(
            board, other_player, root_player, depth
        )

    if depth == 0:

        return evaluate_board(board, root_player)

    if current_player == root_player:

        best_value = float("-inf")

        for row, col in moves:

            new_board = [r.copy() for r in board]

            make_move(new_board, row, col, current_player)

            value = minimax(
                new_board,
                opponent(current_player),
                root_player,
                depth - 1
            )

            best_value = max(best_value, value)

        return best_value

    else:

        best_value = float("inf")

        for row, col in moves:

            new_board = [r.copy() for r in board]

            make_move(new_board, row, col, current_player)

            value = minimax(
                new_board,
                opponent(current_player),
                root_player,
                depth - 1
            )

            best_value = min(best_value, value)

        return best_value

def minimax_strategy(board, player, depth=2):

    if depth < 1:
        raise ValueError("Search depth must be at least 1")

    moves = legal_moves(board, player)

    if not moves:
        return None

    best_move = None

    best_value = float("-inf")

    for row, col in moves:

        new_board = [r.copy() for r in board]

        make_move(new_board, row, col, player)

        value = minimax(
            new_board,
            opponent(player),
            player,
            depth - 1
        )

        if value > best_value:

            best_value = value

            best_move = (row, col)

    return best_move

if __name__ == "__main__":

    from board import initial_board, BLACK, print_board

    board = initial_board()

    print("Initial board:")
    print_board(board)

    print("\nAvailable moves:", legal_moves(board, BLACK))

    print("\nRandom move:", random_strategy(board, BLACK))

    print("Greedy move:", greedy_strategy(board, BLACK))

    for depth in range(1, 5):

        move = minimax_strategy(board, BLACK, depth)

        print(f"Minimax (depth {depth}): {move}")

    print("\nBoard after strategy selection:")
    print_board(board)