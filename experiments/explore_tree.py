from board import BLACK, initial_board
from rules import legal_moves, make_move, next_player


def explore_tree(board, player, depth):

    if depth == 0 or player is None:
        return 1

    moves = legal_moves(board, player)

    total_nodes = 1

    for row, col in moves:

        new_board = [r.copy() for r in board]

        make_move(new_board, row, col, player)

        following_player = next_player(new_board, player)

        total_nodes += explore_tree(
            new_board,
            following_player,
            depth - 1
        )

    return total_nodes


if __name__ == "__main__":

    board = initial_board()

    for depth in range(5):

        nodes = explore_tree(board, BLACK, depth)

        print(f"Depth {depth}: {nodes} nodes")