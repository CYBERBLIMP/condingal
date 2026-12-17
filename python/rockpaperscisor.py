import tkinter as tk
import random
from tkinter import messagebox

# -------------------------------
# GAME VARIABLES
# -------------------------------

player_score = 0
computer_score = 0

choices = ["Rock", "Paper", "Scissors"]

# -------------------------------
# GAME LOGIC
# -------------------------------

def play_game(player_choice):

    global player_score, computer_score

    computer_choice = random.choice(choices)

    player_label.config(text="You chose: " + player_choice)
    computer_label.config(text="Computer chose: " + computer_choice)

    # Winning conditions

    if player_choice == computer_choice:

        result = "IT'S A DRAW!"
        result_label.config(fg="#f1c40f")

    elif (
        (player_choice == "Rock" and computer_choice == "Scissors") or
        (player_choice == "Paper" and computer_choice == "Rock") or
        (player_choice == "Scissors" and computer_choice == "Paper")
    ):

        result = "YOU WIN!"
        player_score += 1
        result_label.config(fg="#2ecc71")

    else:

        result = "COMPUTER WINS!"
        computer_score += 1
        result_label.config(fg="#ff5555")

    # Update result

    result_label.config(text=result)

    # Update score

    score_label.config(
        text=f"YOU: {player_score}     COMPUTER: {computer_score}"
    )


# -------------------------------
# RESET FUNCTION
# -------------------------------

def reset_game():

    global player_score, computer_score

    player_score = 0
    computer_score = 0

    score_label.config(text="YOU: 0     COMPUTER: 0")

    player_label.config(text="You chose: -")
    computer_label.config(text="Computer chose: -")

    result_label.config(text="MAKE YOUR MOVE!", fg="white")


# -------------------------------
# MAIN WINDOW
# -------------------------------

root = tk.Tk()

root.title("Rock Paper Scissors")
root.geometry("650x650")
root.configure(bg="#15152b")
root.resizable(False, False)


# -------------------------------
# TITLE
# -------------------------------

title = tk.Label(
    root,
    text="ROCK PAPER SCISSORS",
    font=("Arial", 25, "bold"),
    bg="#15152b",
    fg="#ffffff"
)

title.pack(pady=25)


subtitle = tk.Label(
    root,
    text="CHALLENGE THE COMPUTER!",
    font=("Arial", 12, "bold"),
    bg="#15152b",
    fg="#aab0ff"
)

subtitle.pack(pady=5)


# -------------------------------
# SCORE BOARD
# -------------------------------

score_frame = tk.Frame(root, bg="#292949")

score_frame.pack(pady=25, padx=40, fill="x")

score_label = tk.Label(
    score_frame,
    text="YOU: 0     COMPUTER: 0",
    font=("Arial", 18, "bold"),
    bg="#292949",
    fg="#ffffff"
)

score_label.pack(pady=18)


# -------------------------------
# CHOICE INFORMATION
# -------------------------------

player_label = tk.Label(
    root,
    text="You chose: -",
    font=("Arial", 14),
    bg="#15152b",
    fg="white"
)

player_label.pack(pady=8)


computer_label = tk.Label(
    root,
    text="Computer chose: -",
    font=("Arial", 14),
    bg="#15152b",
    fg="white"
)

computer_label.pack(pady=8)


# -------------------------------
# RESULT
# -------------------------------

result_label = tk.Label(
    root,
    text="MAKE YOUR MOVE!",
    font=("Arial", 22, "bold"),
    bg="#15152b",
    fg="white"
)

result_label.pack(pady=30)


# -------------------------------
# GAME BUTTONS
# -------------------------------

button_frame = tk.Frame(root, bg="#15152b")

button_frame.pack(pady=15)


rock_button = tk.Button(
    button_frame,
    text="🪨\nROCK",
    font=("Arial", 15, "bold"),
    bg="#e74c3c",
    fg="white",
    width=11,
    height=4,
    relief="flat",
    cursor="hand2",
    command=lambda: play_game("Rock")
)

rock_button.grid(row=0, column=0, padx=8)


paper_button = tk.Button(
    button_frame,
    text="📄\nPAPER",
    font=("Arial", 15, "bold"),
    bg="#3498db",
    fg="white",
    width=11,
    height=4,
    relief="flat",
    cursor="hand2",
    command=lambda: play_game("Paper")
)

paper_button.grid(row=0, column=1, padx=8)


scissors_button = tk.Button(
    button_frame,
    text="✂️\nSCISSORS",
    font=("Arial", 15, "bold"),
    bg="#27ae60",
    fg="white",
    width=11,
    height=4,
    relief="flat",
    cursor="hand2",
    command=lambda: play_game("Scissors")
)

scissors_button.grid(row=0, column=2, padx=8)


# -------------------------------
# RESET BUTTON
# -------------------------------

reset_button = tk.Button(
    root,
    text="RESET SCORE",
    font=("Arial", 12, "bold"),
    bg="#f39c12",
    fg="white",
    width=18,
    height=2,
    relief="flat",
    cursor="hand2",
    command=reset_game
)

reset_button.pack(pady=25)


# -------------------------------
# FOOTER
# -------------------------------

footer = tk.Label(
    root,
    text="GOOD LUCK! HAVE FUN PLAYING!",
    font=("Arial", 10),
    bg="#15152b",
    fg="#8888aa"
)

footer.pack(side="bottom", pady=15)


# -------------------------------
# RUN GAME
# -------------------------------

root.mainloop()