# Two-player tic-tac-toe using a 3x3 NumPy array

import numpy as np

# Declare variables and assign starting values
board = np.full((3, 3), " ")   # 3x3 board, all squares empty
current_player = 1             # player 1 starts
mark = "X"                     # player 1 uses X
row = 0                        # row chosen by the player
col = 0                        # column chosen by the player
move_count = 0                 # number of moves made so far
game_over = False              # becomes True on a win or draw


def print_board(board):
    """Show the board with | between squares."""
    for r in range(3):
        print(" | ".join(board[r]))
        if r < 2:
            print("---------")


def check_win(board, mark):
    """Return True if mark has three in a row, column, or diagonal."""
    for i in range(3):
        if np.all(board[i, :] == mark) or np.all(board[:, i] == mark):
            return True
    if np.all(np.diag(board) == mark) or np.all(np.diag(np.fliplr(board)) == mark):
        return True
    return False


# Main game loop
while not game_over:
    print_board(board)
    try:
        row, col = map(int, input(
            f"Player {current_player} ({mark}), enter row and column (0-2), e.g. 1 2: "
        ).split())
    except ValueError:
        print("Please enter two numbers, like 1 2.")
        continue

    # Check the move is on the board
    if row not in range(3) or col not in range(3):
        print("Row and column must be between 0 and 2.")
        continue

    # Check the square is empty
    if board[row, col] != " ":
        print("That square is already taken. Try again.")
        continue

    # Place the mark and count the move
    board[row, col] = mark
    move_count += 1

    # Check for a win, a draw, or switch players
    if check_win(board, mark):
        print_board(board)
        print(f"Player {current_player} ({mark}) wins!")
        game_over = True
    elif move_count == 9:
        print_board(board)
        print("It's a draw!")
        game_over = True
    elif current_player == 1:
        current_player = 2
        mark = "O"
    else:
        current_player = 1
        mark = "X"
