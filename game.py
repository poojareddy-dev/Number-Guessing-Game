import random

def choose_difficulty():
    print("\nChoose Difficulty:")
    print("1. Easy (1-50, 10 attempts)")
    print("2. Medium (1-100, 7 attempts)")
    print("3. Hard (1-500, 5 attempts)")

    choice = input("Enter choice: ")

    if choice == "1":
        return 50, 10
    elif choice == "2":
        return 100, 7
    elif choice == "3":
        return 500, 5
    else:
        print("Invalid choice! Defaulting to Medium.")
        return 100, 7


while True:
    max_num, max_attempts = choose_difficulty()
    number = random.randint(1, max_num)
    attempt = 0

    print(f"\nGuess the number between 1 and {max_num}")

    while attempt < max_attempts:
        try:
            guess = int(input("Enter your guess: "))
            attempt += 1

            if guess > number:
                print("Too high!")
            elif guess < number:
                print("Too low!")
            else:
                print(f"🎉 Correct! You guessed it in {attempt} attempts.")
                break

            print(f"Attempts left: {max_attempts - attempt}")

        except ValueError:
            print("Please enter a valid number!")

    else:
        print(f"💀 Game Over! The number was {number}")

    again = input("\nDo you want to play again? (y/n): ").lower()
    if again != 'y':
        print("Thanks for playing!")
        break