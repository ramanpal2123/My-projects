one = r'''

     +-----+
     |     |
     0     |
           |
           |
           |
  ==============                
  
'''
two = r'''

     +-----+
     |     |
     0     |
     |     |
           |
           |
  ==============                

'''

three = r'''

     +-----+
     |     |
     0     |
    /|     |
           |
           |
  ==============                

'''

four = r'''

     +-----+
     |     |
     0     |
    /|\    |
           |
           |
  ==============                

'''

five = r'''

     +-----+
     |     |
     0     |
    /|\    |
    /      |
           |
  ==============                

'''

six = r'''

     +-----+
     |     |
     0     |
    /|\    |
    / \    |
           |
  ==============                

'''

print("\nWelcome to Hangman Game!\n")
guessed_word = input("Guess a word: ")


word_spaces = []
for i in guessed_word:
    word_spaces.append('_')

print(word_spaces)
print("You need to fill these blank spaces in 6 chances only ....")

lives = 6
while lives > 0:
    guess = input("Guess a letter: ")
    if guess in guessed_word:
        idx = guessed_word.find(guess)
        word_spaces[idx] = guess
    else:
        lives -= 1
        if lives == 5:
            print(one)
        elif lives == 4:
            print(two)
        elif lives == 3:
            print(three)
        elif lives == 2:
            print(four)
        elif lives == 1:
            print(five)
        else:
            print(six)

    final_word = ""
    for i in word_spaces:
        final_word += i

    if final_word == guessed_word:
        print("You guessed it!")
        print("The word was: " + final_word)
        break


