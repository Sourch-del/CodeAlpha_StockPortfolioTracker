import random

def hangman_game():
    words = ["python", "coding", "hacker", "network", "security"]
    secret_word = random.choice(words)
    guessed_letters = []
    incorrect_guesses = 0
    max_attempts = 6

    print("Welcome to Amrita Hangman Game!")
    print(f"Guess the secret word one letter at a time. You have {max_attempts} incorrect attempts allowed.\n")
    while incorrect_guesses < max_attempts:
        display_word = ""
        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("Word:", display_word.strip())
        print(f"Remaining attempts: {max_attempts - incorrect_guesses}")
        print("Guessed letters:", ", ".join(guessed_letters) if guessed_letters else "None")
        if "_" not in display_word:
            print(f"\nCongratulations! You guessed the word correctly: '{secret_word}'")
            break

        guess = input("\nGuess a letter: ").lower().strip()
        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input. Please enter a single English letter (a-z).\n")
            continue
        if guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try a different letter.\n")
            continue

        guessed_letters.append(guess)
        if guess in secret_word:
            print(f"Correct! '{guess}' is in the word.\n")
        else:
            incorrect_guesses += 1
            print(f"Wrong! '{guess}' is not in the word.\n")
    if incorrect_guesses == max_attempts:
        print(f"Game Over! You've run out of attempts. The secret word was: '{secret_word}'")

if __name__ == "__main__":
    hangman_game()