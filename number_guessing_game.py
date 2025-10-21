import random

def play_game():
    print("\nSelect Difficulty Level:")
    print("1. Easy (1 to 50)")
    print("2. Medium (1 to 100)")
    print("3. Hard (1 to 500)")

    choice = input("Enter your choice (1/2/3): ")

    if choice == '1':
        secret_number = random.randint(1, 50)
        attempts = 7
        print("\nYou selected EASY mode.")
    elif choice == '2':
        secret_number = random.randint(1, 100)
        attempts = 5
        print("\nYou selected MEDIUM mode.")
    elif choice == '3':
        secret_number = random.randint(1, 500)
        attempts = 7
        print("\nYou selected HARD mode.")
    else:
        print("Invalid choice! Defaulting to MEDIUM.")
        secret_number = random.randint(1, 100)
        attempts = 5

    print(f"You have {attempts} attempts. Good luck!\n")

    # Game loop
    for i in range(attempts):
        guess = int(input(f"Attempt {i+1}/{attempts} - Enter your guess: "))

        if guess < secret_number:
            print("Too Low!")
            # Hint system
            if secret_number - guess > 10:
                print("Hint: Much higher!\n")
            else:
                print("Hint: Slightly higher\n")
        elif guess > secret_number:
            print("Too High!")
            # Hint system
            if guess - secret_number > 10:
                print("Hint: Much lower!\n")
            else:
                print("Hint: Slightly lower\n")
        else:
            score = (attempts - i) * 10  # Less attempts = higher score
            print(f"🎉 Correct! You guessed the number!")
            print(f"🏆 Your Score: {score}\n")
            break
    else:
        print(f"❌ Game Over! The correct number was {secret_number}.\n")

# Main loop for Play Again option
while True:
    print("\n🎮 Welcome to the Ultimate Number Guessing Game!")
    play_game()
    replay = input("Do you want to play again? (yes/no): ").lower()
    if replay != 'yes':
        print("Thanks for playing! Goodbye 👋")
        break
