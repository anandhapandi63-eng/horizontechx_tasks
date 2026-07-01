import random

# List of words
WORDS = ["python", "laptop", "tiger", "house", "coding"]

def play_hangman():

    word = random.choice(WORDS)
    guessed_letters = set()
    correct_letters = set()
    max_attempts = 6
    attempts_left = max_attempts

    print("\n" + "=" * 40)
    print("        HANGMAN GAME")
    print("=" * 40)

    while attempts_left > 0:

        # Display word progress
        display_word = ""

        for letter in word:
            if letter in correct_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print(f"\nWord: {display_word}")
        print(f"Attempts Left: {attempts_left}")
        print(f"Guessed Letters: {', '.join(sorted(guessed_letters)) if guessed_letters else 'None'}")

        # Check win condition
        if all(letter in correct_letters for letter in word):
            print("\n🎉 Congratulations! You guessed the word correctly!")
            print(f"Word: {word}")
            return

        guess = input("\nEnter a letter: ").lower().strip()

        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("⚠ Please enter only one alphabet letter.")
            continue

        # Duplicate check
        if guess in guessed_letters:
            print("⚠ You already guessed that letter.")
            continue

        guessed_letters.add(guess)

        # Check guess
        if guess in word:
            correct_letters.add(guess)
            print("✅ Correct Guess!")
        else:
            attempts_left -= 1
            print("❌ Wrong Guess!")

    print("\n💀 Game Over!")
    print(f"The correct word was: {word}")


def main():

    while True:
        play_hangman()

        choice = input("\nDo you want to play again? (y/n): ").lower()

        if choice != 'y':
            print("\nThank you for playing!")
            break


if __name__ == "__main__":
    main()