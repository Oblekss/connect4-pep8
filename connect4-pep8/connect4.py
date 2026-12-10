"""Connect 4: a two-player command-line game."""

ROWS = 6
COLUMNS = 7
EMPTY = "."
SYMBOLS = ("X", "O")
WIN_LENGTH = 4
DIRECTIONS = ((0, 1), (1, 0), (1, 1), (1, -1))


def new_board():
    """Return an empty board as a list of rows."""
    return [[EMPTY for _ in range(COLUMNS)] for _ in range(ROWS)]


def show_board(board):
    """Print the column numbers and the current board."""
    print()
    print(" ".join(str(number) for number in range(1, COLUMNS + 1)))
    for row in board:
        print(" ".join(row))
    print()


def drop_disc(board, column, symbol):
    """Drop a disc into a column.

    Return the row where it landed, or -1 if the column is full.
    """
    for row in range(ROWS - 1, -1, -1):
        if board[row][column] == EMPTY:
            board[row][column] = symbol
            return row
    return -1


def has_won(board, row, column, symbol):
    """Return True if the disc at (row, column) completes a line of four."""
    for row_step, column_step in DIRECTIONS:
        total = 1
        for sign in (1, -1):
            r = row + row_step * sign
            c = column + column_step * sign
            while (0 <= r < ROWS and 0 <= c < COLUMNS
                   and board[r][c] == symbol):
                total += 1
                r += row_step * sign
                c += column_step * sign
        if total >= WIN_LENGTH:
            return True
    return False


def is_full(board):
    """Return True if the top row has no empty cells left."""
    return all(cell != EMPTY for cell in board[0])


def play():
    """Run one game of Connect 4."""
    board = new_board()
    turn = 0
    while True:
        show_board(board)
        symbol = SYMBOLS[turn % 2]
        choice = input(f"Oyuncu {symbol}, sutun sec (1-{COLUMNS}): ")
        if not choice.isdigit() or not 1 <= int(choice) <= COLUMNS:
            print("Yanlis secim, yeniden cehd et.")
            continue
        column = int(choice) - 1
        row = drop_disc(board, column, symbol)
        if row == -1:
            print("Bu sutun doludur.")
            continue
        if has_won(board, row, column, symbol):
            show_board(board)
            print(f"Oyuncu {symbol} qalib gəldi!")
            break
        if is_full(board):
            show_board(board)
            print("Heç-heçə!")
            break
        turn += 1


if __name__ == "__main__":
    play()
