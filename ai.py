import random

from rules import legal_moves, get_flips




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

if __name__ == "__main__":

    from board import initial_board, BLACK

    board = initial_board()

    print("Available moves:", legal_moves(board, BLACK))

    print("\nNormal Greedy:")

    for i in range(10):
        print(greedy_strategy(board, BLACK))

    print("\nRandomised Greedy:")

    for i in range(10):
        print(greedy_strategy(
            board, BLACK, random_tiebreak=True
        ))


   