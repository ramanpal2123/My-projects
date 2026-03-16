import random
font = r'''______________________________________________________________________________________________________
      __                              ______                   _     _                                
    /    )                              /      /               /|   /                  /              
---/----------------__---__---__-------/------/__----__-------/-| -/-----------_--_---/__----__---)__-
  /  --,   /   /  /___) (_ ` (_ `     /      /   ) /___)     /  | /    /   /  / /  ) /   ) /___) /   )
_(____/___(___(__(___ _(__)_(__)_____/______/___/_(___ _____/___|/____(___(__/_/__/_(___/_(___ _/____ 
'''
     #using recursion

    # def check(remaining_attempts):
    #     print(f"You have {remaining_attempts} attempts remaining.")
    #     make_guess = int(input("Make a Guess : "))
    #     if make_guess ==guessed_number:
    #         print(f"You got it! and the number was {guessed_number}.")
    #     else:
    #         if remaining_attempts <= 1:
    #             print("Sorry, you lose.")
    #         else:
    #             if make_guess > guessed_number:
    #                 print("Too high.")
    #             else:
    #                 print("Too low.")
    #             check(remaining_attempts - 1)
    #             pass
    # print('Welcome to Guess the Number.')
    # print("let me think a number between 1 to 50")
    # guessed_number = random.randint(1, 50)
    #
    # difficulty = input("Choose level of difficulty......Type 'easy' or 'hard': ")
    # if difficulty == 'easy':
    #     check(10)
    # elif difficulty == 'hard':
    #     check(5)
    # else:
    #     print("Sorry, I don't understand that difficulty.")



                 # using loop
def game():
    def check(remaining_attempts):
        while (remaining_attempts > 0):
            print(f"You have {remaining_attempts} attempts remaining.")
            make_guess = int(input("Make a Guess : "))
            if make_guess ==guessed_number:
                print(f"You got it! and the number was {guessed_number}.")
                return
            elif make_guess < guessed_number:
                print("Too low.")
            else:
                print("Too high.")
            remaining_attempts -= 1
        print(f"Sorry, you didn't get that because the number was {guessed_number}.")
    print('Welcome to Guess the Number.')
    print("let me think a number between 1 to 50")
    guessed_number = random.randint(1, 50)
    difficulty = input("Choose level of difficulty......Type 'easy' or 'hard': ")
    if difficulty == 'easy':
        check(10)
    elif difficulty == 'hard':
        check(5)
    else:
        print("Sorry, I don't understand that difficulty.")

print(font)
game()