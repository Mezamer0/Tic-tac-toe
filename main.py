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

def drawing_board(board):
    local_element = 3
    print("_"*local_element+"game_board"+"_"*local_element)
    for row in board:
        print(row)


def start_game():
    board = [[' ']*3 for _ in range(3)]
    drawing_board(board)
    return board


def make_move(player, board, x, y):
    if (0 <= x <= 2) and (0 <= y <= 2) and (board[x][y] == " "):
        board[x][y] = player
        print(f"Player {player} makes move at {x},{y}")
    else:
        print("That spot is already taken. Try again.")
        ask_move(player, board)


def ask_move(player, board):
    x, y = input(f"Player {player}'s turn, choice coordinate: ").split()
    make_move(player, board, int(x), int(y))


def check_win(board):
    for line in WIN_LINES:
        (r1, c1), (r2, c2), (r3, c3) = line
        a, b, c = board[r1][c1], board[r2][c2], board[r3][c3]
        if a != ' ' and a == b == c:
             print(f"Player {a} wins!")
             return True
        else:
            return False


if __name__ == '__main__':
    print('Hello in Tic-tac-toe')
    #answer = input("Please choice your element(X or 0)\n")
    GAME_BOARD = start_game()
    cou = 1
    while True:
        current_player = "X" if cou % 2 == 0 else "O"
        ask_move(current_player, board)

        drawing_board(board)

        if check_win(board):
            answer = input("Would you like to play again?(y/n): ")
            if answer == "y":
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
        cou += 1
# See PyCharm help at https://www.jetbrains.com/help/pycharm/
