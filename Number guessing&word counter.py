import random

# Number Guessing Game
def number_guessing_game():
    print("\n--- Number Guessing Game ---")

    number = random.randint(1, 100)
    attempts = 0

    while True:
        guess = int(input("Guess a number between 1 and 100: "))
        attempts += 1

        if guess < number:
            print("Too low! Try again.")
        elif guess > number:
            print("Too high! Try again.")
        else:
            print("Congratulations! You guessed correctly.")
            print("Total attempts:", attempts)
            break


# Word Counter Tool
def word_counter():
    print("\n--- Word Counter Tool ---")

    filename = input("Enter file name: ")

    try:
        with open(filename, "r") as file:
            text = file.read()

        words = text.split()
        characters = len(text)
        lines = len(text.splitlines())

        print("\nWord Count:", len(words))
        print("Character Count:", characters)
        print("Line Count:", lines)

    except FileNotFoundError:
        print("File not found! Please check the file name.")


# Main Menu
while True:
    print("\n===== MAIN MENU =====")
    print("1. Number Guessing Game")
    print("2. Word Counter Tool")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        number_guessing_game()
    elif choice == "2":
        word_counter()
    elif choice == "3":
        print("Thank you for using the program!")
        break
    else:
        print("Invalid choice! Try again.")