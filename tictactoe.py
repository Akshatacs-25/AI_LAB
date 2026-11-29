
# Tic-Tac-Toe Game

board = [" "] * 9

def display_board():
    print()
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("--+---+--")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("--+---+--")
    print(board[6] + " | " + board[7] + " | " + board[8])
    print()

def check_winner(player):
    winning_positions = [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],
        [0, 4, 8],
        [2, 4, 6]
    ]

    for position in winning_positions:
        if (board[position[0]] == player and
            board[position[1]] == player and
            board[position[2]] == player):
            return True

    return False

player = "X"

while True:
    display_board()

    print("Player", player)
    move = int(input("Enter position (1-9): "))

    if move < 1 or move > 9:
        print("Invalid position! Try again.")
        continue

    if board[move - 1] != " ":
        print("Position already occupied! Try again.")
        continue

    board[move - 1] = player

    if check_winner(player):
        display_board()
        print("Player", player, "wins!")
        break

    if " " not in board:
        display_board()
        print("Game is a draw!")
        break

    if player == "X":
        player = "O"
    else:
        player = "X"
