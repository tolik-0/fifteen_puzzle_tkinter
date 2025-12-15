from tkinter import Tk, Canvas
from random import shuffle

# Board settings
BOARD_SIZE = 4
SQUARE_SIZE = 80
EMPTY_SQUARE = BOARD_SIZE ** 2

# Main window and canvas
root = Tk()
root.title("Pythonicway Fifteen")
canvas = Canvas(
    root,
    width=BOARD_SIZE * SQUARE_SIZE,
    height=BOARD_SIZE * SQUARE_SIZE,
    bg="#808080",
)
canvas.pack()

# Puzzle state
board = list(range(1, EMPTY_SQUARE + 1))
correct_board = board.copy()


def draw_board() -> None:
    """Відмалювати поле 4x4 згідно з поточним станом board."""
    canvas.delete("all")
    for i in range(BOARD_SIZE):
        for j in range(BOARD_SIZE):
            index = str(board[BOARD_SIZE * i + j])
            if index != str(EMPTY_SQUARE):
                canvas.create_rectangle(
                    j * SQUARE_SIZE,
                    i * SQUARE_SIZE,
                    j * SQUARE_SIZE + SQUARE_SIZE,
                    i * SQUARE_SIZE + SQUARE_SIZE,
                    fill="#43ABC9",
                    outline="#FFFFFF",
                )
                canvas.create_text(
                    j * SQUARE_SIZE + SQUARE_SIZE / 2,
                    i * SQUARE_SIZE + SQUARE_SIZE / 2,
                    text=index,
                    font="Arial {} italic".format(int(SQUARE_SIZE / 4)),
                    fill="#FFFFFF",
                )


def get_empty_neighbor(index: int) -> int:
    """Повернути індекс порожньої клітинки, якщо вона сусідня, інакше сам index."""
    empty_index = board.index(EMPTY_SQUARE)
    # Координати вибраної плитки
    row, col = divmod(index, BOARD_SIZE)
    erow, ecol = divmod(empty_index, BOARD_SIZE)
    if (row == erow and abs(col - ecol) == 1) or (col == ecol and abs(row - erow) == 1):
        return empty_index
    return index


def show_victory_plate() -> None:
    """Намалювати повідомлення про перемогу."""
    canvas.create_rectangle(0, 0, BOARD_SIZE * SQUARE_SIZE, BOARD_SIZE * SQUARE_SIZE, fill="#000000", stipple="gray50")
    canvas.create_text(
        BOARD_SIZE * SQUARE_SIZE / 2,
        BOARD_SIZE * SQUARE_SIZE / 2,
        text="ПЕРЕМОГА",
        font="Arial 24 bold",
        fill="#FFFFFF",
    )


def click(event) -> None:
    """Обробник кліку: пересунути плитку, якщо поруч з порожньою."""
    x, y = event.x // SQUARE_SIZE, event.y // SQUARE_SIZE
    board_index = x + (y * BOARD_SIZE)
    empty_index = get_empty_neighbor(board_index)
    board[board_index], board[empty_index] = board[empty_index], board[board_index]
    draw_board()
    if board == correct_board:
        show_victory_plate()


def shuffle_board() -> None:
    """Перемішати плитки (просте перемішування без перевірки розв'язуваності)."""
    while True:
        shuffle(board)
        if board != correct_board:
            break


shuffle_board()
draw_board()
canvas.bind("<Button-1>", click)
root.mainloop()
