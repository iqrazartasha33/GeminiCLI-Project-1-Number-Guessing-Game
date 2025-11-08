import random

def number_guess_game():
    """
    This function lets the user guess the number chosen by the computer.
    """
    number = random.randint(1, 100)
    guess = 0

    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")
    print("Try to guess it!")

    while guess != number:
        try:
            guess = int(input("Enter your guess: "))

            if guess < 1 or guess > 100:
                print("Please guess a number between 1 and 100.")
            elif guess < number:
                print("Too low! Try again.")
            elif guess > number:
                print("Too high! Try again.")
            else:
                print(f"🎉 Correct! You guessed the number {number}!")
        except ValueError:
            print("Please enter a valid number.")

if __name__ == "__main__":
    number_guess_game()
