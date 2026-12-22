BOARD_SIZE = 8

EMPTY = "."
BLACK = "B"
WHITE = "W"

DIRECTIONS = (
    (-1, 0),   # Up
    (1, 0),    # Down
    (0, -1),   # Left
    (0, 1),    # Right
    (-1, -1),  # Top-left
    (-1, 1),   # Top-right
    (1, -1),   # Bottom-left
    (1, 1)     # Bottom-right
)

def initial_board():
    board = [
        [EMPTY for col in range(BOARD_SIZE)]
        for row in range(BOARD_SIZE)
    ]

    board[3][3] = BLACK
    board[3][4] = WHITE
    board[4][3] = WHITE
    board[4][4] = BLACK

    return board

def print_board(board):
    print("  " + " ".join(str(i) for i in range(BOARD_SIZE)))

    for index, row in enumerate(board):
        print(index, " ".join(row))

def is_valid_position(row, col):
    return 0 <= row < BOARD_SIZE and 0 <= col < BOARD_SIZE

if __name__ == "__main__":
    board = initial_board()
    print_board(board)

    print("\nBoundary checking:")
    print(is_valid_position(3, 4))
    print(is_valid_position(-1, 4))
    print(is_valid_position(8, 3))

    print("\nNeighbouring positions:")

    row, col = 3, 3

    for dr, dc in DIRECTIONS:
        new_row = row + dr
        new_col = col + dc

        if is_valid_position(new_row, new_col):
            print(new_row, new_col)