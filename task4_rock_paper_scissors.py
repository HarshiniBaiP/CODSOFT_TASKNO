"""CodSoft Task 4: Rock-Paper-Scissors with score tracking."""
import random

CHOICES = ("rock", "paper", "scissors")

def get_result(user, computer):
    if user == computer:
        return "tie"
    if (user, computer) in {
        ("rock", "scissors"),
        ("scissors", "paper"),
        ("paper", "rock"),
    }:
        return "win"
    return "lose"

def main():
    print("===== ROCK-PAPER-SCISSORS =====")
    user_score = 0
    computer_score = 0
    ties = 0

    while True:
        user = input("\nChoose rock, paper, or scissors (or q to quit): ").strip().lower()
        if user == "q":
            break
        if user not in CHOICES:
            print("Invalid choice. Please choose rock, paper, or scissors.")
            continue

        computer = random.choice(CHOICES)
        result = get_result(user, computer)
        print(f"You chose: {user}")
        print(f"Computer chose: {computer}")

        if result == "win":
            user_score += 1
            print("You win this round!")
        elif result == "lose":
            computer_score += 1
            print("Computer wins this round.")
        else:
            ties += 1
            print("It's a tie!")

        print(f"Score — You: {user_score} | Computer: {computer_score} | Ties: {ties}")

    print("\n===== FINAL SCORE =====")
    print(f"You: {user_score} | Computer: {computer_score} | Ties: {ties}")
    print("Thanks for playing!")

if __name__ == "__main__":
    main()
