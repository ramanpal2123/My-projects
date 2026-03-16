
import os


def calculate_start():   #funtion to start a new operation

    a=int(input("Enter first number: "))
    print("+\n-\n*\n/")
    def calculate_continue(current_value): # function to continue with current number
        operation=input("Pick an operation: ")
        b=int(input("Enter next number: "))

        if operation=='+':
            c=current_value+b
            print(f"{current_value} + {b} = {c}")
        elif operation=='-':
            c = current_value - b
            print(f"{current_value} - {b} = {c}")
        elif operation=='*':
            c = current_value * b
            print(f"{current_value} * {b} = {c}")
        elif operation=='/':
            if b != 0:
                c = current_value / b
                print(f"{current_value} / {b} = {c}")
            else:
                c = current_value
                print("Error:Division by zero!")
        else:
            print("Invalid operation")
            c=current_value

            #to check continuity or new or exit the calculation
        continue_or_exit=input(f"enter 'y' to continue calculation with {c} or 'n' to start new calculation or 'q' to quit: ")


        if continue_or_exit == 'y':
            calculate_continue(c)
        elif continue_or_exit == 'n':
            os.system('cls')
            calculate_start()
        elif continue_or_exit == 'q':
            exit()
        else:
            print("Invalid input")
    calculate_continue(a)
calculate_start()