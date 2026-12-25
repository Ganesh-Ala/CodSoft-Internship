# CODSOFT TASK 4 - ROCK PAPER SCISSORS

import random

print("===== ROCK PAPER SCISSORS =====")

choices = ["rock", "paper", "scissors"]

player_score = 0
computer_score = 0
draws = 0

while True:

    print("\nAvailable Choices:")
    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")

    player = input("\nEnter your choice: ").lower()

    if player not in choices:
        print("Invalid choice! Please try again.")
        continue

    computer = random.choice(choices)

    print("\nYour Choice:", player)
    print("Computer Choice:", computer)

    if player == computer:
        print("\nResult: It's a Draw!")
        draws += 1

    elif (
        (player == "rock" and computer == "scissors") or
        (player == "paper" and computer == "rock") or
        (player == "scissors" and computer == "paper")
    ):
        print("\nResult: Congratulations! You Win!")
        player_score += 1

    else:
        print("\nResult: Computer Wins!")
        computer_score += 1

    print("\n===== SCOREBOARD =====")
    print("Your Score:", player_score)
    print("Computer Score:", computer_score)
    print("Draws:", draws)

    replay = input("\nDo you want to play again? (yes/no): ").lower()

    replay = input("\nDo you want to play again? (yes/no): ").lower()

    if replay in ["yes", "y"]:
        continue

    elif replay in ["no", "n"]:
        print("\n===== FINAL SCORE =====")
        print("Your Score:", player_score)
        print("Computer Score:", computer_score)
        print("Draws:", draws)
        print("Thank you for playing!")
        break

    else:
        print("Invalid input! Game will exit.")
        break
        print("\n===== FINAL SCORE =====")
        print("Your Score:", player_score)
        print("Computer Score:", computer_score)
        print("Draws:", draws)
        print("Thank you for playing!")
        break