import random
import csv

# Load words from the CSV dataset
words = []

with open("hangman_english_100_words.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        word = row["word"].strip().lower()

        if word.isalpha() and 5 <= len(word) <= 10:
            words.append(word)

# Check whether words were loaded
if not words:
    print("No suitable words found in the dataset.")
    exit()

# Select a random word
secret_word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Count incorrect guesses
wrong_guesses = 0
max_wrong_guesses = 6

print("Welcome to Hangman!")
print("Guess the word one letter at a time.")

# Main game loop
while wrong_guesses < max_wrong_guesses:

    # Display the hidden word
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Remaining chances:", max_wrong_guesses - wrong_guesses)

    # Check whether the player won
    if all(letter in guessed_letters for letter in secret_word):
        print("Congratulations! You won!")
        break

    # Get the player's guess
    guess = input("Enter a letter: ").lower()

    # Check input validity
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter.")
        continue

    # Check repeated guesses
    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue

    guessed_letters.append(guess)

    # Check whether the guess is correct
    if guess in secret_word:
        print("Correct guess!")
    else:
        wrong_guesses += 1
        print("Wrong guess!")

else:
    print("\nGame Over! You lost.")
    print("The correct word was:", secret_word)
