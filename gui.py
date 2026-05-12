import tkinter as tk
import random

window = tk.Tk()
window.title("Tic Tac Toe")
window.geometry("400x550")
window.configure(bg="#1e1e1e")

board = [""] * 9
buttons = []

current_player = "X"
game_mode = ""


# CHECK WINNER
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

            buttons[a].config(bg="#4CAF50")
            buttons[b].config(bg="#4CAF50")
            buttons[c].config(bg="#4CAF50")

            return True

    return False


# DISABLE BUTTONS
def disable_buttons():

    for button in buttons:
        button.config(state="disabled")


# HOVER EFFECT
def on_enter(event):

    button = event.widget

    if button["text"] == "":
        button.config(bg="#444444")


def on_leave(event):

    button = event.widget

    if button["text"] == "":
        button.config(bg="#2d2d2d")


# ROBOT MOVE
def robot_move():

    empty_positions = []

    for i in range(9):
        if board[i] == "":
            empty_positions.append(i)

    if empty_positions:

        move = random.choice(empty_positions)

        board[move] = "O"

        buttons[move]["text"] = "O"
        buttons[move]["fg"] = "#ff4d4d"

        if check_winner("O"):

            status_label.config(text="Robot Wins!")
            disable_buttons()
            return

        status_label.config(text="Your Turn (X)")


# BUTTON CLICK
def button_click(index):

    global current_player

    if board[index] == "":

        board[index] = current_player

        buttons[index]["text"] = current_player

        # COLOR X AND O
        if current_player == "X":
            buttons[index]["fg"] = "#00ccff"
        else:
            buttons[index]["fg"] = "#ff4d4d"

        # CHECK WINNER
        if check_winner(current_player):

            status_label.config(text=f"Player {current_player} Wins!")
            disable_buttons()
            return

        # ROBOT MODE
        if game_mode == "robot":

            robot_move()

        # MULTIPLAYER MODE
        else:

            if current_player == "X":
                current_player = "O"
            else:
                current_player = "X"

            status_label.config(text=f"Player {current_player}'s Turn")


# RESET GAME
def reset_game():

    global board
    global current_player

    board = [""] * 9
    current_player = "X"

    for button in buttons:

        button.config(
            text="",
            state="normal",
            bg="#2d2d2d"
        )

    status_label.config(text="Choose Game Mode")


# START MULTIPLAYER
def start_multiplayer():

    global game_mode

    game_mode = "multiplayer"

    reset_game()

    status_label.config(text="Player X's Turn")


# START ROBOT MODE
def start_robot():

    global game_mode

    game_mode = "robot"

    reset_game()

    status_label.config(text="Your Turn (X)")


# TITLE
title = tk.Label(
    window,
    text="Tic Tac Toe",
    font=("Arial", 28, "bold"),
    bg="#1e1e1e",
    fg="white"
)

title.pack(pady=15)


# MULTIPLAYER BUTTON
multi_button = tk.Button(
    window,
    text="Multiplayer",
    font=("Arial", 14),
    width=15,
    bg="#3a3a3a",
    fg="white",
    activebackground="#555555",
    cursor="hand2",
    command=start_multiplayer
)

multi_button.pack(pady=5)


# ROBOT BUTTON
robot_button = tk.Button(
    window,
    text="Play vs Robot",
    font=("Arial", 14),
    width=15,
    bg="#3a3a3a",
    fg="white",
    activebackground="#555555",
    cursor="hand2",
    command=start_robot
)

robot_button.pack(pady=5)


# RESET BUTTON
reset_button = tk.Button(
    window,
    text="Restart Game",
    font=("Arial", 14),
    width=15,
    bg="#3a3a3a",
    fg="white",
    activebackground="#555555",
    cursor="hand2",
    command=reset_game
)

reset_button.pack(pady=5)


# STATUS LABEL
status_label = tk.Label(
    window,
    text="Choose Game Mode",
    font=("Arial", 14),
    bg="#1e1e1e",
    fg="white"
)

status_label.pack(pady=15)


# GAME FRAME
frame = tk.Frame(window, bg="#1e1e1e")
frame.pack()


# CREATE GRID
for row in range(3):
    for col in range(3):

        index = row * 3 + col

        button = tk.Button(
            frame,
            text="",
            font=("Arial", 30, "bold"),
            width=4,
            height=2,
            bg="#2d2d2d",
            fg="white",
            activebackground="#444444",
            relief="flat",
            cursor="hand2",
            command=lambda i=index: button_click(i)
        )

        button.grid(row=row, column=col, padx=5, pady=5)

        # HOVER EFFECT
        button.bind("<Enter>", on_enter)
        button.bind("<Leave>", on_leave)

        buttons.append(button)


window.mainloop()