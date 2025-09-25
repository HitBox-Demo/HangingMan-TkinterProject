import random

# This is a simple Hangman game where a player guesses letters to reveal a hidden word.
# The hangman figure is drawn progressively with each wrong guess.

# Hangman Arts, representing the hangman figure at different stages of wrong guesses
# Each key represents the number of wrong guesses, and the value is a tuple of strings
# that form the hangman figure when printed line by line
hangman_arts = {0: ("      ","        ","        "),
                1: ("     0","        ","        "),
                2: ("     0","     |  ","        "),
                3: ("     0","    /|  ","        "),        #This more of AssembleMan than Hangman tho..
                4: ("     0","    /|\\","        "),
                5: ("     0","    /|\\","    /   "),
                6: ("     0","    /|\\","    / \\")}

# List of possible words to guess in the game
# These words are used as the secret words that players need to guess
words = ("Cat","dog","sun","food","home","man","child","friend","family","thing","car","day",
        "book","eye","hand","world","school","group","country","problem","part",
        "place","week","company","system","program","question","number", "night","point",
        "water","room","mother","area","money","story","fact","month","lot","right","study",
        "job","word","business", "issue", "side", "kind", "head", "house", "service", "father", "power",
        "hour","game","line","end","member","law","city","community","name","president","team",
        "minute","idea","kid","body","information","back","parent", "face", "others", "level", "office",
        "door","health","person","art","war","history","party","result","change","morning","reason",
        "research","girl","guy","moment","air","teacher","force","education")

# Function to display the current hangman figure based on the number of wrong guesses
# Parameters:
#   wrong_guesses: integer representing how many incorrect guesses have been made
def display_man(wrong_guesses):
    print("***********")
    for line in hangman_arts[wrong_guesses]:
        print(line)
    print("***********")

# Function to display the current state of the guessed word with underscores for unknown letters
# Parameters:
#   hint: list of characters representing the current state of the guessed word
def display_hint(hint):
    print(" ".join(hint))

# Function to display the full answer word at the end of the game
# Parameters:
#   answer: string containing the correct word to be displayed
def display_answer(answer):
    print(" ".join(answer))

# Main game function that controls the game flow
def main():
    # Select a random word from the words tuple as the secret word
    answer = random.choice(words)
    
    # Create a hint list with underscores for each letter in the answer
    hint = ["_"]*len(answer)
    
    # Initialize counter for wrong guesses (max is 6 based on hangman_arts)
    wrong_guesses = 0
    
    # Set to keep track of all letters that have been guessed
    guessed_letters = set()
    
    # Flag to control the game loop
    is_running = True

    # Main game loop - continues until the game is won or lost
    while is_running:
        # Display the current hangman figure
        display_man(wrong_guesses)
        
        # Display the current state of the word being guessed
        display_hint(hint)
        
        # Prompt the player to enter a letter
        guess = input("Enter a letter: ").lower()

        # Input validation: check if the input is a single alphabetic character
        if len(guess) != 1 or not guess.isalpha():
            print("invalid input")
            continue

        # Check if this letter has already been guessed
        if guess in guessed_letters:
            print(f"{guess} is already guess")
            continue

        # Add the new guess to the set of guessed letters
        guessed_letters.add(guess)

        # Check if the guessed letter is in the answer
        if guess in answer:
            # If correct, reveal all occurrences of this letter in the hint
            for i in range(len(answer)):
                if answer[i] == guess:
                    hint[i] = guess
        else:
            # If incorrect, increment the wrong guess counter
            wrong_guesses += 1

        # Check win condition: all letters have been guessed correctly
        if "_" not in hint:
            display_man(wrong_guesses)
            display_answer(answer)
            print("YOU WIN!")
            is_running = False
        
        # Check lose condition: too many wrong guesses
        elif wrong_guesses >= len(hangman_arts) - 1:
            display_man(wrong_guesses)
            display_answer(answer)
            print("YOU LOSE!")
            is_running = False

# Entry point of the program
# This ensures the main() function runs only when the script is executed directly
if __name__ == "__main__":
    main()
