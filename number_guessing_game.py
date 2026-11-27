"""
Project 2: Number Guessing Game
Features: random number, difficulty levels, higher/lower hints,
attempt counter, replay, and best (lowest) attempts.
Run: python number_guessing_game.py
"""

import random

DIFFICULTIES = {
    "1": ("Easy", 1, 10),
    "2": ("Medium", 1, 50),
    "3": ("Hard", 1, 100),
}


def choose_difficulty():
    while True:
        print("\nChoose difficulty:")
        print("1. Easy   (number from 1 to 10)")
        print("2. Medium (number from 1 to 50)")
        print("3. Hard   (number from 1 to 100)")
        choice = input("Enter 1, 2, or 3: ").strip()

        if choice in DIFFICULTIES:
            return DIFFICULTIES[choice]

        print("Invalid choice. Please select 1, 2, or 3.")


def get_guess(low, high):
    while True:
        try:
            guess = int(input(f"Guess a number ({low}-{high}): "))
            if low <= guess <= high:
                return guess
            print(f"Please enter a number between {low} and {high}.")
        except ValueError:
            print("Invalid input. Enter a whole number.")


def play_round():
    level, low, high = choose_difficulty()
    secret_number = random.randint(low, high)
    attempts = 0

    print(f"\nYou selected {level}. Try to guess the secret number!")

    while True:
        guess = get_guess(low, high)
        attempts += 1

        if guess < secret_number:
            print("Too low! Try a higher number.")
        elif guess > secret_number:
            print("Too high! Try a lower number.")
        else:
            print(f"Correct! The number was {secret_number}.")
            print(f"You guessed it in {attempts} attempt(s).")
            return level, attempts


def main():
    print("===== NUMBER GUESSING GAME =====")
    best_attempts = {}

    while True:
        level, attempts = play_round()

        if level not in best_attempts or attempts < best_attempts[level]:
            best_attempts[level] = attempts
            print(f"New best score for {level}: {attempts} attempt(s)!")

        print("\nBest scores:")
        for difficulty, score in best_attempts.items():
            print(f"{difficulty}: {score} attempt(s)")

        replay = input("\nWould you like to play again? (y/n): ").strip().lower()
        if replay not in ("y", "yes"):
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
