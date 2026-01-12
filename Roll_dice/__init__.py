import random

class Dice:
    is_On=True
    while is_On:
        choice=input("you want to roll dice (y/n)").lower()
        if choice=="y":
            val1=random.randint(1,6)
            val2=random.randint(1,6)
            print(f"({val1},{val2})")
        elif choice == 'n':
            print("Thanks for playing 😊")
            is_On=False
        else:
            print("invalid choice")

