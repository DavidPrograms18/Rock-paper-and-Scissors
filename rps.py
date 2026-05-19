import random
print("Welcome to Vintage Reborn!!!")
print("Today we will be playing a fan favourite Rock ,Paper ,Scissors")
print("0 is for rock, 1 is for paper, 2 is for scissors")
print("///////////////////////////////////////////////////////////////")

def turn(player):
    if player == 0:
        return "Rock"
    elif player == 1:
        return "Paper"
    elif player == 2:
        return "Scissors"
    return None

def rps():
    computer = random.choice([0, 1, 2])
    user = int(input("Please select a number [0, 1, 2]: "))
    print(f"Computer chose: {turn(computer)}")
    print(f"You choose: {turn(user)}")
    if computer == 0 and user == 2:
        print("The computer wins!")
    elif computer == 1 and user == 0:
        print("The computer wins!")
    elif computer == 2 and user == 1:
        print("The computer wins!")
    elif computer == user:
        print("Tie game")
    else:
        print("You win")

def main():
    rps()
    again = input("Would you like to play again? (y/n): ").lower()
    if again == "y":
        main()
    elif again == "n":
        print("Thank you for playing")
if __name__ == "__main__":
    main()