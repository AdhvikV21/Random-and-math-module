import random #importing random module

while True: #iterate loop
    user_action = input ("Enter a choice(rock, paper,scissors): ")
    possible_actions = ["rock", "paper", "scissors"]
    #using random function
    computer_action = random.choice(possible_actions)
    print(f"\nYou choose (user_action), computer chose (computer_action).\n") 

#conditions to check who won the game
    if user_action == computer_action:
        print(f"Both players selected {user_action}. It's a tie!")
    elif user_action == "rock":
        if computer_action == "scissors":
            print(f"Rock smashes scissors! You win!")
        else: 
            user_action == "paper"
        if computer_action == "rock":
            print(f"Paper covers rock! You win!")
        else: 
            user_action == "scissors"
        if computer_action == "paper":
            print(f"scissors cuts paper! You win!")

 