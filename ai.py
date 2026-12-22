import random

from rules import legal_moves, get_flips




def random_strategy(board, player):

    moves = legal_moves(board, player)

    if not moves:
        return None

    return random.choice(moves)


def greedy_strategy(board, player):

    moves = legal_moves(board, player)

    if not moves:
        return None

    best_move = None
    max_flips = -1

    for row, col in moves:

        flips = get_flips(board, row, col, player)

        flip_count = len(flips)

        if flip_count > max_flips:

            max_flips = flip_count
            best_move = (row, col)

    return best_move


if __name__ == "__main__":

    from board import initial_board, BLACK

    board = initial_board()

    print("Available moves:", legal_moves(board, BLACK))

    print("Random move:", random_strategy(board, BLACK))

    print("Greedy move:", greedy_strategy(board, BLACK))



   