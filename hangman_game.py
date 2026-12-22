
import random

words = [
    "python",
    "computer",
    "programming",
    "developer",
    "database",
    "keyboard",
    "internet",
    "software",
    "function",
    "variable"
]

# 1. Hangman stages
HANGMAN_STAGES = [
    """
       +---+
       |   |
       O   |
      /|\\  |
      / \\  |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
      /    |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|   |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
       |   |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
           |
           |
           |
    =========
    """,
    """
       +---+
       |   |
           |
           |
           |
           |
    =========
    """
]


# 2. Select random word
def select_word():
    return random.choice(words)


# 3. Display hidden word
def display_word(secret_word, guessed_letters):

    display = ""

    for letter in secret_word:

        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)


# 4. Get guess from user
def get_guess(guessed_letters):

    while True:

        guess = input("\nEnter a letter: ").lower().strip()

        if len(guess) != 1:
            print("Enter only one letter.")

        elif not guess.isalpha() or not guess.isascii():
            print("Please enter an English alphabet letter.")

        elif guess in guessed_letters:
            print("You already guessed this letter!")

        else:
            return guess


# 5. Check the guessed letter
def check_guess(guess, secret_word):

    if guess in secret_word:
        print("Correct Guess!")
        return True

    else:
        print("Wrong Guess!")
        return False


# 6. Play the game
def play_game():

    secret_word = select_word()

    guessed_letters = []

    attempts = 6

    wrong_guesses = 0

    print("\n================================")
    print("       WELCOME TO HANGMAN")
    print("================================")

    print("\nGuess the secret word!")
    print("You have", attempts, "wrong attempts available.")

    while attempts > 0:

        # Display hangman stage
        print(HANGMAN_STAGES[wrong_guesses])

        # Display hidden word
        display_word(secret_word, guessed_letters)

        print("\nRemaining attempts:", attempts)

        print("Guessed letters:",
              ", ".join(guessed_letters) if guessed_letters else "None")

        # Get player input
        guess = get_guess(guessed_letters)

        guessed_letters.append(guess)

        # Check the guess
        if check_guess(guess, secret_word):

            pass

        else:

            attempts -= 1

            wrong_guesses += 1

        # Winning condition
        if all(letter in guessed_letters for letter in secret_word):

            print("\n================================")
            print("       CONGRATULATIONS!")
            print("================================")

            print("You guessed the word:", secret_word)

            print("You won the game!")

            return

    # Losing condition (outside while loop)
    print(HANGMAN_STAGES[wrong_guesses])

    print("\n================================")
    print("          GAME OVER")
    print("================================")

    print("The correct word was:", secret_word)

    print("You ran out of attempts!")


# 7. Play again
def play_again():

    while True:

        choice = input(
            "\nDo you want to play again? (yes/no): "
        ).lower().strip()

        if choice in ["yes", "y"]:
            return True

        elif choice in ["no", "n"]:
            return False

        else:
            print("Invalid choice! Please enter yes or no.")


# 8. Main function
def main():

    while True:

        play_game()

        if not play_again():

            print("\nThank you for playing Hangman!")

            break


# 9. Program execution
if __name__ == "__main__":
    main()
