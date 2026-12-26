
import tkinter as tk
import random
from tkinter import messagebox

# Game variables
number = random.randint(1, 100)
attempts = 5
score = 0

def check_guess():
    global attempts, score, number

    try:
        guess = int(entry.get())
    except ValueError:
        result.config(text="Please enter a valid number!")
        return

    if attempts <= 0:
        return

    if guess == number:
        score += 10
        result.config(text="🎉 YOU WON!", fg="green")
        score_label.config(text=f"Score: {score}")
        guess_btn.config(state="disabled")

    else:
        attempts -= 1

        if guess < number:
            result.config(text="Too Low! Try Again", fg="orange")
        else:
            result.config(text="Too High! Try Again", fg="orange")

        chances_label.config(text=f"Chances Left: {attempts}")

        if attempts == 0:
            result.config(text=f"GAME OVER! Number was {number}", fg="red")
            guess_btn.config(state="disabled")

    entry.delete(0, tk.END)


def play_again():
    global number, attempts

    number = random.randint(1, 100)
    attempts = 5

    result.config(text="Start Guessing!", fg="white")
    chances_label.config(text="Chances Left: 5")
    entry.delete(0, tk.END)
    guess_btn.config(state="normal")


# Main Window
root = tk.Tk()
root.title("Number Guessing Game")
root.geometry("500x550")
root.configure(bg="#172554")

# Heading
title = tk.Label(
    root, text="🎮 NUMBER GUESSING GAME",
    font=("Arial", 20, "bold"),
    bg="#172554", fg="white"
)
title.pack(pady=25)

# Instructions
instruction = tk.Label(
    root, text="Guess a number between 1 and 100",
    font=("Arial", 13),
    bg="#172554", fg="#93C5FD"
)
instruction.pack(pady=10)

# Entry
entry = tk.Entry(root, font=("Arial", 18), justify="center")
entry.pack(pady=20)

# Guess Button
guess_btn = tk.Button(
    root, text="CHECK GUESS",
    font=("Arial", 13, "bold"),
    bg="#2563EB", fg="white",
    command=check_guess
)
guess_btn.pack(pady=10)

# Result
result = tk.Label(
    root, text="Start Guessing!",
    font=("Arial", 16, "bold"),
    bg="#172554", fg="white"
)
result.pack(pady=20)

# Chances
chances_label = tk.Label(
    root, text="Chances Left: 5",
    font=("Arial", 14),
    bg="#172554", fg="yellow"
)
chances_label.pack(pady=10)

# Score
score_label = tk.Label(
    root, text="Score: 0",
    font=("Arial", 14, "bold"),
    bg="#172554", fg="#4ADE80"
)
score_label.pack(pady=10)

# Play Again
again_btn = tk.Button(
    root, text="🔄 PLAY AGAIN",
    font=("Arial", 13, "bold"),
    bg="#16A34A", fg="white",
    command=play_again
)
again_btn.pack(pady=25)

root.mainloop()
