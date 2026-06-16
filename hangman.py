import random

# Step 1: List of predefined words
words = ["python", "apple", "school", "computer", "hangman"]

# Step 2: Randomly choose a word
secret_word = random.choice(words)

# Step 3: Initialize variables
guessed_letters = []
attempts = 6

print("===== WELCOME TO HANGMAN GAME =====")
print("Guess the word one letter at a time!")
print("You have 6 incorrect guesses.\n")

# Game loop
while attempts > 0:
    display_word = ""

    # Build the display word
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    # Check if the word is fully guessed
    if "_" not in display_word:
        print("🎉 Congratulations! You guessed the word:", secret_word)
        break

    # Take user input
    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet letter.")
        continue

    # Check if already guessed
    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    # Store guessed letter
    guessed_letters.append(guess)

    # Check correctness
    if guess in secret_word:
        print("✅ Correct Guess!")
    else:
        attempts -= 1
        print("❌ Wrong Guess!")
        print("Remaining Attempts:", attempts)

# If user loses
if attempts == 0:
    print("\n💀 Game Over!")
    print("The correct word was:", secret_word)
