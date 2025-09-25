import tkinter as tk
from tkinter import messagebox
import random
import os

# This is a simple Hangman game where a classic word-guessing game where one player selects a word, and the other player tries to guess it letter by letter
# The hangman figure is drawn progressively with each wrong guess.
# The guessing player wins if they guess the word correctly before the drawing is complete. 

#---------------------------------------------------------------------------------------

# This version of Hangman uses tkinter to create a graphical interface instead of CLI
# Key concepts: GUI widgets, event handling, game state management

#---------------------------------------------------------------------------------------


# -----------Load Words----------------
def load_words_from_file(filename="words.txt"):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(script_dir, filename)

    if not os.path.exists(path):
        messagebox.showerror("Error", f"{filename} not found.")
        return []
    
    # Read and clean words from file
    with open(path, "r", encoding="utf-8") as f:
        return [line.strip().lower() for line in f if line.strip().isalpha()]


# ---------Stats Management------------------
def load_stats(filename="stats.txt"):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(script_dir, filename)
    if not os.path.exists(path):
        return {"wins": 0, "losses": 0}
    
    # Parse stats from file
    with open(path, "r") as f:
        lines = f.readlines()
    stats = {"wins": 0, "losses": 0}
    for line in lines:
        if line.startswith("wins:"):
            stats["wins"] = int(line.split(":")[1].strip())
        elif line.startswith("losses:"):
            stats["losses"] = int(line.split(":")[1].strip())
    return stats

def save_stats(stats, filename="stats.txt"):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(script_dir, filename)
    with open(path, "w") as f:
        f.write(f"wins: {stats['wins']}\n")
        f.write(f"losses: {stats['losses']}\n")


# -----------Game Logic----------------
# Filter words by length based on difficulty
def get_word_by_difficulty(words, level):
    if level == 'easy':
        filtered = [w for w in words if 3 <= len(w) <= 4]
    elif level == 'medium':
        filtered = [w for w in words if 5 <= len(w) <= 7]
    else: # level == 'hard'
        filtered = [w for w in words if len(w) >= 8]
    return random.choice(filtered)


# -----------GUI Application----------------
class HangmanApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Hangman Game")     # TITLE 
        self.root.geometry("400x500")       # Window Res

        # Load the data files :
        self.words = load_words_from_file()
        self.stats = load_stats()

        # Hangman ASCII - visual representation of wrong guesses
        self.hangman_stages = [
            "     +----+\n     |    |\n          |\n          |\n          |\n    =========",
            "     +----+\n     |    |\n     O    |\n          |\n          |\n    =========",
            "     +----+\n     |    |\n     O    |\n     |    |\n          |\n    =========",
            "     +----+\n     |    |\n     O    |\n    /|    |\n          |\n    =========",
            "     +----+\n     |    |\n     O    |\n    /|\\   |\n          |\n    =========",
            "     +----+\n     |    |\n     O    |\n    /|\\   |\n    /     |\n    =========",
            "     +----+\n     |    |\n     O    |\n    /|\\   |\n    / \\   |\n    ========="
        ]

        self.create_start_screen()

    def create_start_screen(self):
        self.clear_screen()
        # Title and stats display
        tk.Label(self.root, text="Hangman Game", font=("Arial", 24)).pack(pady=20)
        tk.Label(self.root, text=f"Wins: {self.stats['wins']} | Losses: {self.stats['losses']}", font=("Arial", 14)).pack(pady=10)

        # Difficulty selection
        tk.Label(self.root, text="Select Difficulty", font=("Arial", 14)).pack(pady=10)
        tk.Button(self.root, text="Easy", command=lambda: self.start_game('easy')).pack(pady=5)
        tk.Button(self.root, text="Medium", command=lambda: self.start_game('medium')).pack(pady=5)
        tk.Button(self.root, text="Hard", command=lambda: self.start_game('hard')).pack(pady=5)

    def start_game(self, difficulty):
        # Select word based on difficulty
        self.answer = get_word_by_difficulty(self.words, difficulty)

        # Initialize game state
        self.hint = ["_"] * len(self.answer)  # Hidden word display
        self.wrong_guesses = 0  # Track incorrect guesses
        self.guessed_letters = set()  # Track all guessed letters
        self.max_attempts = len(self.hangman_stages) - 1
        
        # Create game interface
        self.game_screen()

    def game_screen(self):
        self.clear_screen()

        # Hangman visual display
        self.hangman_label = tk.Label(self.root, text=self.hangman_stages[self.wrong_guesses], font=("Courier", 14))
        self.hangman_label.pack(pady=10)

        # Word display (with underscores)
        self.hint_label = tk.Label(self.root, text=" ".join(self.hint), font=("Arial", 18))
        self.hint_label.pack(pady=10)

        # Guessed letters display
        self.guessed_label = tk.Label(self.root, text="Guessed: ", font=("Arial", 12))
        self.guessed_label.pack(pady=5)

        # Input field for guesses
        self.entry = tk.Entry(self.root, font=("Arial", 14))
        self.entry.pack(pady=5)
        self.entry.bind("<Return>", self.make_guess)  # Fixed: bind to self.entry

        # Guess Button (use pack for consistency)
        self.guess_button = tk.Button(self.root, text="Guess", command=self.make_guess)
        self.guess_button.pack(pady=5)  # Changed from grid() to pack()


    # Game Mechanics Method
    def make_guess(self, event=None):
        guess = self.entry.get().lower().strip()
        self.entry.delete(0, tk.END)

        # Err Catch : Input validation
        if not guess.isalpha():
            messagebox.showwarning("Invalid Input", "Please enter a letter or word.")
            return
        
        # Err Catch : Duplication guesses
        if guess in self.guessed_letters:
            messagebox.showinfo("Repeated Guess", f"You already guessed '{guess}'.")
            return

        # Add to guessed letters
        self.guessed_letters.add(guess)

        if len(guess) > 1:
            # word guess
            if guess == self.answer:
                self.hint = list(self.answer)
                self.end_game(True)
                return
            else:
                self.wrong_guesses += 1
        else:
            # letter guess
            if guess in self.answer:
                for i, letter in enumerate(self.answer):
                    if letter == guess:
                        self.hint[i] = guess
            else:
                # Increment wrong guesses
                self.wrong_guesses += 1

        # Update display
        self.update_display()

        if "_" not in self.hint:
            self.end_game(True)
        elif self.wrong_guesses >= self.max_attempts:
            self.end_game(False)

    def update_display(self):
        self.hangman_label.config(text=self.hangman_stages[self.wrong_guesses])
        self.hint_label.config(text=" ".join(self.hint))
        self.guessed_label.config(text="Guessed: " + ", ".join(sorted(self.guessed_letters)))

    def end_game(self, win):
        if win: # Win condition: all letters revealed
            messagebox.showinfo("Game Over", f"You Win! The word was '{self.answer}'.")
            self.stats["wins"] += 1
        else:   # Lose condition: max wrong guesses reached (6)
            messagebox.showinfo("Game Over", f"You Lose! The word was '{self.answer}'.")
            self.stats["losses"] += 1
        save_stats(self.stats)
        self.create_start_screen()

    # Clear all widgets from the window
    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

# --------Run Game-------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = HangmanApp(root)
    root.mainloop()