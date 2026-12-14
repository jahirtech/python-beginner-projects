
import random

# ==========================
#  Create the Player class
# ===========================  

class Player:

    def __init__(self, name):
        self.name = name

    def get_name(self):
        return self.name

# ====================================
#  Create the GuessNumberGame class
# ====================================
    
class GuessNumberGame:

    def __init__(self, player):

        self.player = player
        self.secret_number = random.randint(1, 100)
        self.attempts = 0
        self.max_attempts = 7

    def check_guess(self, guess):

        self.attempts += 1

        if guess < self.secret_number:
            print("Too Low! Try Again.")

        elif guess > self.secret_number:
            print("Too High! Try Again.")

        else:
            print("Congratulations! You Won!")
            return True

        return False

    def start_game(self):

        print("\nWelcome to Guess the Number Game!")
        print(f"Hello, {self.player.get_name()}!")

        print("I have generated a number between 1 and 100.")

        while self.attempts < self.max_attempts:

            try:
                guess = int(input("\nEnter your guess: "))

                if guess < 1 or guess > 100:
                    print("Please enter a number between 1 and 100.")
                    continue

                if self.check_guess(guess):
                    print(f"Total Attempts: {self.attempts}")
                    return

                remaining = self.max_attempts - self.attempts

                print(f"Attempts Remaining: {remaining}")

            except ValueError:
                print("Invalid Input! Please enter an integer.")

        print("\nGame Over! You Lost.")
        print(f"The secret number was: {self.secret_number}")
        
# =========================
#       Main Function
# =========================

def main():

    print("===== GUESS THE NUMBER GAME =====")

    name = input("Enter your name: ")

    player = Player(name)

    game = GuessNumberGame(player)

    game.start_game()


if __name__ == "__main__":
    main()
    