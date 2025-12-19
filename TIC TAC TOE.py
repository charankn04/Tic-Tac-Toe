import tkinter as tk
import random

#GUI 
window = tk.Tk()
window.title("Tic Tac Toe")
window.minsize(420, 520)

status = tk.Label(
    window,
    text="Player X's turn",
    font=("Arial", 20, "bold")
)
status.grid(row=0, column=0, columnspan=3, pady=10)

#VARIABLES
player = "X"
button = []
board = [None] * 9
gameover = False

mode = "PVP"
difficulty = "Easy"
win = [
    (0,1,2),(3,4,5),(6,7,8),
    (0,3,6),(1,4,7),(2,5,8),
    (0,4,8),(2,4,6)
]

#LOGIC
def checkwin(p, highlight=True):
    for a, b, c in win:
        if board[a] == board[b] == board[c] == p:
            if highlight:
                for i in (a, b, c):
                    button[i].config(bg="lightgreen")
            return True
    return False

#Computer Move
def computer_move():
    global player, gameover

    if gameover:
        return

    if difficulty == "Hard":
        for i in range(9):
            if board[i] is None:
                board[i] = "O"
                if checkwin("O", False):
                    button[i].config(text="O")
                    checkwin("O")
                    status.config(text="Computer wins!!")
                    gameover = True
                    return
                board[i] = None

        for i in range(9):
            if board[i] is None:
                board[i] = "X"
                if checkwin("X", False):
                    board[i] = "O"
                    button[i].config(text="O")
                    player = "X"
                    status.config(text="Player X's turn")
                    return
                board[i] = None

        empty = [i for i in range(9) if board[i] is None]
        i = random.choice(empty)
        board[i] = "O"
        button[i].config(text="O")

    else:  # Easy
        empty = [i for i in range(9) if board[i] is None]
        i = random.choice(empty)
        board[i] = "O"
        button[i].config(text="O")

    if all(board):
        status.config(text="Draw!!")
        gameover = True
        return

    player = "X"
    status.config(text="Player X's turn")

# Button Press
def press(i):
    global player, gameover

    if gameover or board[i] is not None:
        return

    board[i] = player
    button[i].config(text=player)

    if checkwin(player):
        status.config(text=f"Player {player} wins!!")
        gameover = True
        return

    if all(board):
        status.config(text="Draw!!")
        gameover = True
        return

    player = "O" if player == "X" else "X"

    if mode == "PVC" and player == "O":
        status.config(text="Computer's turn")
        window.after(300, computer_move)
    else:
        status.config(text=f"Player {player}'s turn")

#Restart
def restart():
    global board, player, gameover
    board = [None] * 9
    player = "X"
    gameover = False
    status.config(text="Player X's turn")
    for b in button:
        b.config(text="", bg="SystemButtonFace")

#Mode and Difficulty
def set_mode(m):
    global mode
    mode = m
    restart()
    if mode == "PVC":
        easy_btn.grid()
        hard_btn.grid()
        
    else:
        easy_btn.grid_remove()
        hard_btn.grid_remove()
       
def set_difficulty(d):
    global difficulty
    difficulty = d
    restart()
#some error fix
for r in range(1, 4):
    window.rowconfigure(r, weight=1)
for c in range(3):
    window.columnconfigure(c, weight=1)

#BUTTONS
for i in range(9):
    b = tk.Button(
        window,
        text="",
        font=("Arial", 36, "bold"),
        relief="solid",
        bd=2,
        command=lambda i=i: press(i)
    )
    b.grid(
        row=1 + i // 3,
        column=i % 3,
        sticky="nsew",
        padx=0,
        pady=0
    )
    button.append(b)

#CONTROLS
tk.Button(window, text="Player vs Player",
          command=lambda: set_mode("PVP")).grid(row=4, column=0)

tk.Button(window, text="Vs Computer",
          command=lambda: set_mode("PVC")).grid(row=4, column=1)

tk.Button(window, text="Restart",
          command=restart).grid(row=4, column=2)

easy_btn = tk.Button(window, text="Easy",
                     command=lambda: set_difficulty("Easy"))
hard_btn = tk.Button(window, text="Hard",
                     command=lambda: set_difficulty("Hard"))


easy_btn.grid(row=5, column=0)
hard_btn.grid(row=5, column=1)


easy_btn.grid_remove()
hard_btn.grid_remove()

window.mainloop()
