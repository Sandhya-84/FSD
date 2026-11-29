import random

while True:
    target = random.randint(1, 100)
    attempts = 0
    print("\n Number Guessing Game (1 to 100)")

    while True:
        guess = int(input("Enter your guess: "))
        attempts += 1
        diff = abs(target - guess)

        if guess == target:
            print(f"Correct! You guessed {target} in {attempts} attempts.")
            break
        elif diff <= 5:
            hint = "Very Hot!"
        elif diff <= 15:
            hint = "Warm!"
        else:
            hint = "Cold!"


    replay = input("\nDo you want to play again? (y/n): ").strip().lower()
    if replay != "y":
        print("Thanks for playing!")
        break