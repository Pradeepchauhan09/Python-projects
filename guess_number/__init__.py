import random

class Guess_number:
    is_True=True
    guess=random.randint(1,100)
    count =0
    while is_True:
        try:
            number_guess=int(input("take a guess between 1 and 100 you have 5 chance"
                               "\n if wanna give up write 0 : "))
            count += 1
            if number_guess == guess:
                print(f"your guess correct {guess}, you win")
                break
            elif count > 5:
                print("you lose")
                is_True = False
            elif number_guess > guess:
                print(f"too high {count}")
            elif number_guess < guess:
                print(f"too low {count}")
            else:
                print("you lose")
        except ValueError:
            print("enter a valid number")


