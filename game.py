import random


def get_difficulty():
    """Prompt the user to select a difficulty level.
    Returns (low, high, max_attempts, label).
    """
    print("\nSelect difficulty:")
    print("  1. Easy   (1-50,  10 attempts)")
    print("  2. Medium (1-100,  7 attempts)")
    print("  3. Hard   (1-500, 10 attempts)")

    while True:
        choice = input("Enter 1, 2, or 3: ").strip()
        if choice == "1":
            return 1, 50, 10, "Easy"
        elif choice == "2":
            return 1, 100, 7, "Medium"
        elif choice == "3":
            return 1, 500, 10, "Hard"
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


def play_game(low, high, max_attempts, label):
    """Play one round of the guessing game.
    Returns attempts taken, or None if the player ran out of guesses.
    """
    secret = random.randint(low, high)
    attempts = 0

    print(f"\n[{label}] I'm thinking of a number between {low} and {high}.")
    print(f"You have {max_attempts} attempts. Good luck!\n")

    while attempts < max_attempts:
        remaining = max_attempts - attempts
        try:
            raw = input(f"Attempt {attempts + 1}/{max_attempts} — Your guess: ").strip()
            guess = int(raw)
        except ValueError:
            print("Please enter a whole number.")
            continue

        if guess < low or guess > high:
            print(f"Out of range! Guess between {low} and {high}.")
            continue

        attempts += 1

        if guess < secret:
            print("Too low!")
        elif guess > secret:
            print("Too high!")
        else:
            print(f"\nCorrect! You guessed it in {attempts} attempt{'s' if attempts != 1 else ''}.")
            return attempts

    print(f"\nOut of attempts! The number was {secret}.")
    return None   # player lost


def main():
    print("=" * 45)
    print("       NUMBER GUESSING GAME")
    print("=" * 45)

    best_scores = {}   # key: label -> best attempts (lower is better)

    while True:
        low, high, max_attempts, label = get_difficulty()
        result = play_game(low, high, max_attempts, label)

        if result is not None:
            prev_best = best_scores.get(label)
            if prev_best is None or result < prev_best:
                if prev_best is not None:
                    print(f"NEW BEST for {label}! ({prev_best} -> {result} attempts)")
                else:
                    print(f"First win on {label}: {result} attempts recorded as best.")
                best_scores[label] = result
            else:
                print(f"Your best on {label} is still {prev_best} attempts.")

        print("\n--- Best Scores ---")
        if best_scores:
            for diff_label in ["Easy", "Medium", "Hard"]:
                score = best_scores.get(diff_label)
                if score:
                    print(f"  {diff_label}: {score} attempts")
        else:
            print("  No wins yet.")

        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("\nThanks for playing! Goodbye.")
            break


if __name__ == "__main__":
    main()
