
import random

# Main game loop
while True:

    print("\n===== NUMBER GUESSING GAME =====")
    print("1. Easy   (1-20, 7 attempts)")
    print("2. Medium (1-50, 6 attempts)")
    print("3. Hard   (1-100, 5 attempts)")

    # Select difficulty level
    level = input("\nSelect difficulty: ")

    if level == "1":
        max_number = 20
        attempts = 7

    elif level == "2":
        max_number = 50
        attempts = 6

    elif level == "3":
        max_number = 100
        attempts = 5

    else:
        print("Invalid selection!")
        continue

    # Generate a random number
    random_number = random.randint(1, max_number)

    print(f"\nGuess a number between 1 and {max_number}.")

    won = False

    # Guessing loop
    while attempts > 0:

        try:
            guess = int(input("Your guess: "))

            if guess < 1 or guess > max_number:
                print(f"Enter a number between 1 and {max_number}.")
                continue

        except ValueError:
            print("Please enter a valid number.")
            continue

        # Check the guess
        if guess < random_number:
            print("The number is larger!")

        elif guess > random_number:
            print("The number is lower!")

        else:
            print("\nThat's right! You won!")
            won = True
            break

        # Decrease remaining attempts
        attempts -= 1

        print("Remaining attempts:", attempts)

    # Display game result
    if not won:
        print("\nGame over!")
        print("The correct number was:", random_number)

    # Ask to play again
    play_again = input("\nDo you want to play again? (y/n): ").lower()

    if play_again != "y":
        print("\nThanks for playing!")
        break
