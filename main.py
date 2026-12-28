WIN_LINES = [
    [(0, 0), (0, 1), (0, 2)],  # строка 0
    [(1, 0), (1, 1), (1, 2)],  # строка 1
    [(2, 0), (2, 1), (2, 2)],  # строка 2
    [(0, 0), (1, 0), (2, 0)],  # столбец 0
    [(0, 1), (1, 1), (2, 1)],  # столбец 1
    [(0, 2), (1, 2), (2, 2)],  # столбец 2
    [(0, 0), (1, 1), (2, 2)],  # диагональ \
    [(0, 2), (1, 1), (2, 0)],  # диагональ /
]

def drawing_board(grid):
    print("\n   0   1   2")
    print("  ┌───┬───┬───┐")
    for i, row in enumerate(grid):
        print(f"{i} │ {' │ '.join(row)} │")
        if i < 2:
            print("  ├───┼───┼───┤")
    print("  └───┴───┴───┘")


def start_game():
    grid = [[' ']*3 for _ in range(3)]
    drawing_board(grid)
    return grid


def make_move(player, grid, x, y):
    if (0 <= x <= 2) and (0 <= y <= 2) and (grid[x][y] == " "):
        grid[x][y] = player
        print(f"Player {player} makes move at {x},{y}")
    else:
        print("That spot is already taken. Try again.")
        ask_move(player, grid)


def ask_move(player, grid):
    x, y = input(f"Player {player}'s turn, choice coordinate: ").split()
    make_move(player, grid, int(x), int(y))


def check_win(grid):
    for line in WIN_LINES:
        (r1, c1), (r2, c2), (r3, c3) = line
        a, b, c = grid[r1][c1], grid[r2][c2], grid[r3][c3]
        if a != ' ' and a == b == c:
             print(f"Player {a} wins!")
             return True
    return False


if __name__ == '__main__':
    print('Hello in Tic-tac-toe')
    #answer = input("Please choice your element(X or 0)\n")
    board = start_game()
    cou = 1
    while True:
        current_player = "X" if cou % 2 else "O"
        ask_move(current_player, board)
        drawing_board(board)
        cou += 1

        if check_win(board):
            if input("Would you like to play again?(y/n): ") == "y":
                board = start_game()
                cou = 1
            else:
                break

        if cou == 10:
            answer = input("Draw. Would you like to play again?(y/n): ")
            if answer == "y":
                board = start_game()
                cou = 1
            else:
                break

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
