import random

from rules import legal_moves


def random_strategy(board, player):

    moves = legal_moves(board, player)

    if not moves:
        return None

    return random.choice(moves)


if __name__ == "__main__":

    from board import initial_board, BLACK

    board = initial_board()

    print("Available moves:", legal_moves(board, BLACK))

    for i in range(5):
        print("Computer selected:", random_strategy(board, BLACK))