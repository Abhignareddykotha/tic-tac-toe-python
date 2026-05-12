import random

board = [" ", " ", " ",
         " ", " ", " ",
         " ", " ", " "]


def print_board():
    print()
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("--+---+--")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("--+---+--")
    print(board[6] + " | " + board[7] + " | " + board[8])
    print()


def check_winner(player):

    winning_combinations = [
        [0,1,2],
        [3,4,5],
        [6,7,8],
        [0,3,6],
        [1,4,7],
        [2,5,8],
        [0,4,8],
        [2,4,6]
    ]

    for combo in winning_combinations:
        a, b, c = combo

        if board[a] == board[b] == board[c] == player:
            return True

    return False


def robot_move():

    empty_positions = []

    for i in range(9):
        if board[i] == " ":
            empty_positions.append(i)

    move = random.choice(empty_positions)

    return move


print("TIC TAC TOE")
print()
print("1. Multiplayer")
print("2. Play vs Robot")

mode = input("Choose mode: ")

current_player = "X"

for turn in range(9):

    print_board()

    # HUMAN PLAYER
    if current_player == "X":
        move = int(input("Player X choose position (1-9): ")) - 1

    else:

        # ROBOT MODE
        if mode == "2":
            move = robot_move()
            print("Robot chose:", move + 1)

        # MULTIPLAYER MODE
        else:
            move = int(input("Player O choose position (1-9): ")) - 1

    # Check occupied spot
    if board[move] != " ":
        print("Spot already taken!")
        continue

    board[move] = current_player

    # Winner check
    if check_winner(current_player):
        print_board()

        if mode == "2" and current_player == "O":
            print("Robot wins!")
        else:
            print(f"Player {current_player} wins!")

        break

    # Switch players
    if current_player == "X":
        current_player = "O"
    else:
        current_player = "X"

else:
    print_board()
    print("It's a draw!")