import tkinter as tk
from tkinter import messagebox
import random

# Function to handle user's choice
def play(user_choice):
    options = ['Rock', 'Paper', 'Scissors']
    computer_choice = random.choice(options)
    
    # Determine the winner
    if user_choice == computer_choice:
        result = "It's a tie!"
    elif (user_choice == 'Rock' and computer_choice == 'Scissors') or \
         (user_choice == 'Paper' and computer_choice == 'Rock') or \
         (user_choice == 'Scissors' and computer_choice == 'Paper'):
        result = "You win!"
    else:
        result = "Computer wins!"

    # Display results
    result_label.config(text=f"Your choice: {user_choice}
Computer's choice: {computer_choice}
Result: {result}")

# Function to reset the game
def reset_game():
    result_label.config(text="Make your choice!")

# Create main window
root = tk.Tk()
root.title("Rock-Paper-Scissors Game")
root.geometry("400x300")
root.resizable(False, False)

# Add a title label
title_label = tk.Label(root, text="Rock-Paper-Scissors", font=("Helvetica", 16, "bold"))
title_label.pack(pady=10)

# Add result label
result_label = tk.Label(root, text="Make your choice!", font=("Helvetica", 12), justify="center")
result_label.pack(pady=20)

# Create buttons for user choices
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

rock_button = tk.Button(button_frame, text="Rock", width=10, command=lambda: play('Rock'))
rock_button.grid(row=0, column=0, padx=5)

paper_button = tk.Button(button_frame, text="Paper", width=10, command=lambda: play('Paper'))
paper_button.grid(row=0, column=1, padx=5)

scissors_button = tk.Button(button_frame, text="Scissors", width=10, command=lambda: play('Scissors'))
scissors_button.grid(row=0, column=2, padx=5)

# Reset button
reset_button = tk.Button(root, text="Reset", width=10, command=reset_game)
reset_button.pack(pady=10)

# Run the Tkinter event loop
root.mainloop()