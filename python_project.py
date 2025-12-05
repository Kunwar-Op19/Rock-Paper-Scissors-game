import random

def get_computer_choice():
    return random.choice(["rock", "paper", "scissors"])

def get_winner(user, computer):
    if user == computer:
        return "It's a tie!"

    if (user == "rock" and computer == "scissors") or \
       (user == "paper" and computer == "rock") or \
       (user == "scissors" and computer == "paper"):
        return "You win!"

    return "Computer wins!"

def main():
    print("===== ROCK PAPER SCISSORS =====\n")
    print("Type 'exit' to quit the game.\n")

    while True:
        user_choice = input("Enter rock/paper/scissors: ").lower()

        if user_choice == "exit":
            print("\nThanks for playing!")
            break

        if user_choice not in ["rock", "paper", "scissors"]:
            print("Invalid choice! Try again.\n")
            continue

        computer_choice = get_computer_choice()

        print("You chose:", user_choice)
        print("Computer chose:", computer_choice)

        result = get_winner(user_choice, computer_choice)
        print(result + "\n")

if __name__ == "__main__":
    main()
