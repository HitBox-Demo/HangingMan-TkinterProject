import random

# This is Classic Hangman game, in Python Language
# You have six tries to reveal each letter before the man got hangs, with each progressively wrong guesses

#This more of assemble man that hanging man
#This is prototype....
#Valid point i guess?

#hangman Arts, which will be shown 
hangman_arts = {0: ("      ","        ","        "),
                1: ("     0","        ","        "),
                2: ("     0","     |  ","        "),
                3: ("     0","    /|  ","        "),
                4: ("     0","    /|\\","        "),
                5: ("     0","    /|\\","    /   "),
                6: ("     0","    /|\\","    / \\")}

#The uses words in this game
words = ("Cat","dog","sun","food","home","man","child","friend","family","thing","car","day",
        "book","eye","hand","world","school","group","country","problem","part",
        "place","week","company","system","program","question","number", "night","point",
        "water","room","mother","area","money","story","fact","month","lot","right","study",
        "job","word","business", "issue", "side", "kind", "head", "house", "service", "father", "power",
        "hour","game","line","end","member","law","city","community","name","president","team",
        "minute","idea","kid","body","information","back","parent", "face", "others", "level", "office",
        "door","health","person","art","war","history","party","result","change","morning","reason",
        "research","girl","guy","moment","air","teacher","force","education")

#Display Hangman Arts
def display_man(wrong_guesses):
    print("***********")
    for line in hangman_arts[wrong_guesses]:
        print(line)
        print("***********")
#Display current guessed word
def display_hint(hint):
    print(" ".join(hint))
#Display the answer at the end
def display_answer(answer):
    print(" ".join(answer))

def main():
    answer = random.choice(words)  #Choose the word by random
    hint = ["_"]*len(answer)       #Replace the letters with "_"
    wrong_guesses = 0              #Initilized the guesses
    guessed_letters = set()        #Keep track of the guessed letter
    is_running = True              #flag

    while is_running:
        display_man(wrong_guesses)
        display_hint(hint)
        guess = input("Enter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():  # Error Catch :  invalid input
            print("invalid input")
            continue

        if guess in guessed_letters:                # Error Catch :  duplicated input
            print(f"{guess} is already guess")
            continue

        guessed_letters.add(guess)

        #Checked if the guessed letter in the answer
        if guess in answer:
            for i in range(len(answer)):            #If right, reveal the letter
                if answer[i] == guess:
                    hint[i] = guess
        else:                                       #If not, increment the wrong counter
            wrong_guesses += 1

    #Check Condition: 
        #Win condition
        # If the words guess successfully
        if "_" not in hint:
            display_man(wrong_guesses)
            display_answer(answer)
            print("YOU WIN!")
            is_running = False

        #Lose condition
        # If too many Wrong guess
        elif wrong_guesses >= len(hangman_arts) - 1:
            display_man(wrong_guesses)
            display_answer(answer)
            print("YOU LOSE!")
            is_running = False
            
if __name__ == "__main__":
    main()
