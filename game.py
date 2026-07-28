import random


def play_game():
    print("=" * 40)
    print("🎯 Welcome to the Number Guessing Game!")
    print("=" * 40)

    # Generate a random number between 1 and 100
    secret_number = random.randint(1, 100)
    attempts = 0

    print("I have selected a number between 1 and 100.")
    print("Try to guess it!")

    while True:
        try:
            guess = int(input("\nEnter your guess: "))
            attempts += 1

            if guess < secret_number:
                print("📉 Too low! Try again.")

            elif guess > secret_number:
                print("📈 Too high! Try again.")

            else:
                print(f"\n🎉 Congratulations!")
                print(f"You guessed the correct number: {secret_number}")
                print(f"You took {attempts} attempt(s).")
                break

        except ValueError:
            print("❌ Please enter a valid number.")


def main():
    while True:
        play_game()

        choice = input("\nDo you want to play again? (yes/no): ").lower()

        if choice != "yes":
            print("\n👋 Thanks for playing!")
            break


# Start the game
main()