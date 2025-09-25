import random
import os

# This is a simple Hangman game where a player guesses iether letters to reveal a hidden word to word itself if they know.
# The hangman figure is drawn progressively with each wrong guess.

# ----- ------ ASCII Hangman  ------ -------
# Improved Hangman Arts , representing the hangman figure at different stages of wrong guesses

hangman_stages = [
    """
     +----+
     |    |   - - - - - - - - - - - - \\
          |  /  What a nice lamp post | 
          | / wait a minute..         |
          | - - - - -- - - - - - - - -/
          |
    =========""",
    """
     +----+
     |    |    
     O    |  - - - - - - - - - - -\\
          | / Off with his head!! |
          | - - - - - - - - - - - /
          |
    =========""",
    """
     +----+
     |    |   - - - - - - - - - - -\\
     O    |  / Sup man, how are you |
     |    | / 'hanging' there :3    |
          | - - - - - - - - - - -  /
          |
    =========""",
    """
     +---+
     |   |
     O   |  - - - - - - - - - - - \\
    /|   | / 3 wrongs, come on now |
         | - - - - - - - - - - - - /
         |
    =========""",
    """
     +----+
     |    |
     O    |  - - - - - - - - - \\
    /|\\   | /  4 and counting  |
          | - - - - - - - - -  /
          |
    =========""",
    """
     +----+
     |    |
     O    |  - - - - - - - - - - - - \\
    /|\\   | /  5 now, getting closes |
    /     | - - - - - - - - - - - - -/
          |
    =========""",
    """
     +----+
     |    |
     O    |  - - - - - - - - - - -\\
    /|\\   | /  And he died.. shame |
    / \\   | - - - - - - - - - - - -/
          |
    ========="""
]

# ----- ------ Words list/ Words file  ------ -------
# Words list
# words = (
#    "cat", "dog", "sun", "food", "home", "man", "child", "friend", "family", "thing", "car", "day",
#    "book", "eye", "hand", "world", "school", "group", "country", "problem", "part",
#    "place", "week", "company", "system", "program", "question", "number", "night", "point",
#    "water", "room", "mother", "area", "money", "story", "fact", "month", "lot", "right", "study",
#    "job", "word", "business", "issue", "side", "kind", "head", "house", "service", "father", "power",
#    "hour", "game", "line", "end", "member", "law", "city", "community", "name", "president", "team",
#    "minute", "idea", "kid", "body", "information", "back", "parent", "face", "others", "level", "office",
#    "door", "health", "person", "art", "war", "history", "party", "result", "change", "morning", "reason",
#    "research", "girl", "guy", "moment", "air", "teacher", "force", "education")

# Load words from file
def load_words_from_file(filename="words.txt"):
    # locate file relative to the script file to avoid working-directory issues
    script_dir = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(script_dir, filename)

    if not os.path.exists(path):
        print(f" Error: {filename} not found at {path}")
        print(f" Current working directory: {os.getcwd()}") # Check for file directory
        os.chdir(r"C:\Users\ASUS\Desktop\Python Game\Hangman\HangMan")  # Change the path directory
        print(f" Current working directory: {os.getcwd()}")
        return []
    
    # Try again after changing directory
        path = os.path.join(os.getcwd(), filename)
        if not os.path.exists(path):
            print("Still can't find the file.")
            return []
    
    with open(path, "r" ,encoding="utf-8") as f:
        words = [line.strip().lower() for line in f if line.strip().isalpha()]
    
    if not words:
        print(f" Error: {filename} loaded but no valid alpha words found.")
    return words

# ----- ------ Score Keeper and loader ------ -------
# Filter words by difficulty level
# easy : 3 - 4 length, medium : 5 - 7 length, hard : 8 and above
def get_word_by_difficulty(words,level):
    if level == 'easy':
        filtered = [w for w in words if 3 <= len(w) <= 4]
    elif level == 'medium':
        filtered = [w for w in words if 5 <= len(w) <= 7]
    elif level == 'hard':
        filtered = [w for w in words if len(w) >= 8]
    else:
        print("Invalid difficulty. Defaulting to 'medium'.") # If chosen difficulty didnt clear, 'medium' lvl automatic selected
        filtered = [w for w in words if 5 <= len(w) <= 7]

    return random.choice(filtered)

# ----- ------ Score Keeper and loader ------ -------
# Display Hangman
def display_man(wrong_guesses):
    print(hangman_stages[wrong_guesses])

# Display current guessed letters
def display_hint(hint):
    print("Word: ", " ".join(hint))

# Show the answer at the end
def display_answer(answer):
    print("Answer: ", " ".join(answer))

# ----- ------ Score Keeper and loader ------ -------
# Load stats from file - stats.txt (keeps the score)

def load_stats(filename="stats.txt"):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(script_dir, filename)

    # Defaulting 0 for both wins and losses, if 'stats.txt' cannot be find
    if not os.path.exists(path):
        print(f"Current working directory: {os.getcwd()}")
        return {"wins": 0, "losses": 0}

    with open(path, "r") as f:
        lines = f.readlines()

    stats = {"wins": 0, "losses": 0}
    for line in lines:
        if line.startswith("wins:"):
            stats["wins"] = int(line.split(":")[1].strip())
        elif line.startswith("losses:"):
            stats["losses"] = int(line.split(":")[1].strip())

    return stats


# Save stats to file
def save_stats(stats, filename="stats.txt"):
    # Get absolute path without changing CWD
    script_dir = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(script_dir, filename)

    with open(path, "w") as f:
        f.write(f"wins: {stats['wins']}\n")
        f.write(f"losses: {stats['losses']}\n")


# ----- ------ Main  ------ -------
# Main Module
def play_game(words,stats):
    print("=== Welcome to Hangman ===")
    print("Select difficulty: easy / medium / hard")   # Game Difficulties
    difficulty = input("Your choice: ").lower()
    answer = get_word_by_difficulty(words,difficulty).lower()

    hint = ["_"] * len(answer)
    wrong_guesses = 0
    guessed_letters = set()
    max_attempts = len(hangman_stages) - 1
    is_running = True

    while is_running:
        display_man(wrong_guesses)
        display_hint(hint)
        print("Guessed letters:", " ".join(sorted(guessed_letters)))

        # Promp User input
        guess = input("Please Enter a letter or Word: ").lower() 

        # Error Catch : Invalid Input (symbol,couple of letters)
        if not guess.isalpha():
            print(" - - - Invalid input. Enter a single letter. - - - ")
            continue
        
        # Error Catch : Duplicated Guess
        if guess in guessed_letters:
            print(f" - - - You already guessed - - - '{guess}'")
            continue

        guessed_letters.add(guess)

        # full words guess
        if len(guess)> 1:
            if guess == answer:
                hint = list(answer) # show the full words
                display_hint(hint)
                print("---- Congrats for guess the word!! -----")
                stats["wins"] += 1
                break
            else:
                print("----- Wrong guess!! -----")
                wrong_guesses += 1
        else:
            # Single letter guess
            if guess in answer:
                for i in range(len(answer)):
                    if answer[i] == guess:
                        hint[i] = guess
            else:
                wrong_guesses += 1

        if "_" not in hint:
            display_man(wrong_guesses)
            display_answer(answer)
            print("--- YOU WIN! ---")
            stats["wins"] += 1
            is_running = False
        elif wrong_guesses >= max_attempts:
            display_man(wrong_guesses)
            display_answer(answer)
            print("--- YOU LOSE! ---")
            stats["losses"] += 1
            is_running = False

# ----- ------ Game Starts and Replay ------ -------
# Start and replay loop
def main():
    words = load_words_from_file()
    if not words:
        return
    
    # Plus Stats for each loop
    stats = load_stats()
    print("=== Welcome to Hangman ===")
    print(f"Current stats - Wins: {stats['wins']}, Losses: {stats['losses']}\n")

    playing = True
    while playing:
        play_game(words,stats)
        save_stats(stats)
        again = input("Do you want to play again? (y/n): ").lower()
        # If the user put other the 'y', then display stats and Thanks.
        if again != "y":
            playing = False
            print(f"\nFinal stats - Wins: {stats['wins']}, Losses: {stats['losses']}")
            print("Thanks for playing My simple game : Hangman!")

# Entry point of the program
# This ensures the main() function runs only when the script is executed directly
if __name__ == "__main__":
    main()
