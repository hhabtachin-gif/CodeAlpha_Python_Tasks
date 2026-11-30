"""Task 1: Hangman - a simple word-guessing game for the terminal."""
import random

WORDS = ["python", "program", "keyboard", "function", "variable", "computer"]
MAX_LIVES = 6


def play():
    word = random.choice(WORDS)
    guessed = set()
    lives = MAX_LIVES

    print("=== HANGMAN ===")
    print(f"Guess the word. You have {MAX_LIVES} wrong guesses.\n")

    while lives > 0:
        display = " ".join(c if c in guessed else "_" for c in word)
        print(f"Word: {display}")
        print(f"Lives: {lives} | Guessed: {' '.join(sorted(guessed)) or '-'}")

        if all(c in guessed for c in word):
            print(f"\nYou won! The word was '{word}'.")
            return

        guess = input("Enter a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.\n")
        elif guess in guessed:
            print("You already guessed that letter.\n")
        else:
            guessed.add(guess)
            if guess in word:
                print("Good guess!\n")
            else:
                lives -= 1
                print("Wrong guess!\n")

    print(f"Game over! The word was '{word}'.")


if __name__ == "__main__":
    while True:
        play()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break
        print()
