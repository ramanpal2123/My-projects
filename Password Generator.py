import random


small_letter = []
letter = ['A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z','a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
numbers = ['0','1','2','3','4','5','6','7','8','9']
symbols = ['!','#','$','%','&','*','(',')','^','+','-','@','/','~','_']

print("Welcome to Password Generator")

letter_length = int(input("How many letters you like in your password to be?\n"))
num_length = int(input("How many numbers you like in your password to be?\n"))
sym_length = int(input("How many symbols you like in your password to be?\n"))


password_list = []

for i in range(0,letter_length):
    char = random.choice(letter)
    password_list += char
for i in range(0,sym_length):
    char= random.choice(symbols)
    password_list += char
for i in range(0,num_length):
    char = random.choice(numbers)
    password_list += char
# print(password_list)
random.shuffle(password_list)
password = ""
for i in range(0,len(password_list)):
    password += password_list[i]
print(password)
print("Hope you got your desired password!!!!!!!!!!!!!! ")