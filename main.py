import random
choice =["rock","paper","scissors"]
computer = random.choice(choice)
player =input("choose rock, paper, or scissors:").lower()
print("You chose:", player)
print("computer chose:", computer)
if player == computer:
    print("its a tie!")
elif(player =="rock" and computer == "scissors"):
    print("You win!")
elif player == "scissors" and computer == "paper":
    print("You win")
else:
    print("Computer wins!")