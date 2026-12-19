# CodeAlpha Task 1: Hangman Game
# The computer picks a secret word and you guess it one letter at a time.
# Each word comes with a clue. You lose after 6 wrong guesses.
# After each round you can play again or quit.

import random

# The 5 words the game can choose from, each with a clue
words = {
    "python": "A popular programming language",
    "coding": "Writing instructions for a computer",
    "laptop": "A portable computer",
    "keyboard": "You type on it",
    "monitor": "The screen of a computer",
}
max_wrong = 6                       # wrong guesses allowed

print("Welcome to Hangman!")

while True:                         # outer loop: one round of the game per turn
    secret = random.choice(list(words.keys()))   # pick a new random word
    clue = words[secret]            # look up the clue for that word
    guessed = []                    # letters the player has tried
    wrong = 0                       # number of wrong guesses so far

    while wrong < max_wrong:        # inner loop: one guess per turn
        # Build the word with underscores for letters not guessed yet, e.g. p _ t _ _ _
        display = ""
        for letter in secret:
            if letter in guessed:
                display += letter + " "
            else:
                display += "_ "

        print("\nClue:", clue)
        print("Word:", display)
        if len(guessed) > 0:        # only show the list once there is a guess
            print("Guessed:", ", ".join(sorted(guessed)))

        # No underscores left means the player found every letter
        if "_" not in display:
            print("You win! The word was:", secret)
            break

        guess = input("Guess a letter: ").lower().strip()

        if len(guess) != 1:
            print("Please type one letter.")
        elif guess in guessed:
            print("You already guessed that letter.")
        elif guess in secret:
            guessed.append(guess)
            print("Good guess!")
        else:
            guessed.append(guess)
            wrong += 1
            print("Wrong! Guesses left:", max_wrong - wrong)

    # The inner loop also ends when the guesses run out
    if wrong == max_wrong:
        print("\nGame over! The word was:", secret)

    # Ask whether to start another round
    again = input("\nPlay again (y) or quit (q)? ").lower().strip()
    if again not in ["y", "yes"]:
        print("Thanks for playing!")
        break                       # leaves the outer loop and ends the program
