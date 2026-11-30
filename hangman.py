
import random

# 1. Read words from the text file
with open("words.txt", "r") as file:
    words = file.read().splitlines()

# Remove empty lines and convert words to lowercase
words = [word.strip().lower() for word in words
         if word.strip().isalpha()]

# 2. Select a random word
secret_word = random.choice(words)

# 3. ASCII Hangman stages
stages = [
    # Stage 0
    """
      +---+
      |   |
          |
          |
          |
          |
    =========
    """,

    # Stage 1 - Head
    """
      +---+
      |   |
      O   |
          |
          |
          |
    =========
    """,

    # Stage 2 - Body
    """
      +---+
      |   |
      O   |
      |   |
          |
          |
    =========
    """,

    # Stage 3 - Left arm
    """
      +---+
      |   |
      O   |
     /|   |
          |
          |
    =========
    """,

    # Stage 4 - Right arm
    """
      +---+
      |   |
      O   |
     /|\\  |
          |
          |
    =========
    """,

    # Stage 5 - Left leg
    """
      +---+
      |   |
      O   |
     /|\\  |
     /    |
          |
    =========
    """,

    # Stage 6 - Right leg
    """
      +---+
      |   |
      O   |
     /|\\  |
     / \\  |
          |
    =========
    """
]

# 4. Initialize variables
attempts = 0
limits = 6
guessed_letters = set()

print("================================")
print("    WELCOME TO HANGMAN GAME")
print("================================")

# 5. Display initial Hangman stage
print(stages[attempts])

# 6. Main game loop
while attempts < limits and not all(
    letter in guessed_letters for letter in secret_word
):

    # Display hidden word
    display = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display += letter.upper() + " "
        else:
            display += "_ "

    print("Word:", display)
    print("Guessed letters:", guessed_letters)
    print("Remaining attempts:", limits - attempts)

    # 7. Get user input
    guess = input("Guess a letter: ").lower().strip()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet letter!")
        continue

    # 8. Check duplicate guesses
    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.add(guess)

    # 9. Check whether the guess is correct
    if guess in secret_word:
        print("Correct guess!")

    else:
        print("Wrong guess!")
        attempts += 1
        print(stages[attempts])

# 10. Final result
if all(letter in guessed_letters for letter in secret_word):
    print("Congratulations! You won!")
    print("The word was:", secret_word.upper())

else:
    print("Game Over! You lost.")
    print("The correct word was:", secret_word.upper())
