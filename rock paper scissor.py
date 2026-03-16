import random
rock = 0
paper = 1
scissor = 2
stop  = 0
while stop != -1:
    stop = int(input("Enter -1 to stop "))
    user_input = int(input("Enter your choice: 0 for rock or 1 for paper or 2 for scissor : "))
    if user_input >= 3 or user_input < 0 :
        print("Invalid choice, You lose!")
        print("Play again")
        break
    computer_input = random.randint(0, 2)
    print("The computer chooses : ", computer_input)
    if user_input == computer_input:
        print("Draw")
    if user_input == 0 and computer_input == 1 :
        print("You lose!")
    elif user_input == 0 and computer_input == 2 :
        print("You win!")
    elif computer_input == 0 and user_input == 1 :
        print("You win!")
    elif computer_input == 0 and user_input == 2 :
        print("You lose!")
    elif user_input == 1 and computer_input == 2 :
        print("You lose!")
    elif user_input == 2 and computer_input == 1 :
        print("You win!")
print("\nThank you for playing!")
