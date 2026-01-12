import random

class RockPaperScissors:
    def __init__(self):
        self.rps = ['rock', 'paper', 'scissor']
        self.user_win = 0
        self.comp_win = 0

    def play(self):
        while True:
            comp_choice = random.choice(self.rps)
            user_choice = input("rock/paper/scissor or result: ").lower()

            if user_choice == "result":
                break

            print("Computer chose:", comp_choice)

            if comp_choice == user_choice:
                print("Draw")

            elif (comp_choice == 'rock' and user_choice == 'paper') or \
                 (comp_choice == 'paper' and user_choice == 'scissor') or \
                 (comp_choice == 'scissor' and user_choice == 'rock'):
                print("User wins")
                self.user_win += 1

            elif user_choice in self.rps:
                print("Computer wins")
                self.comp_win += 1

            else:
                print("Invalid input")

        print(f"\nUser wins: {self.user_win}")
        print(f"Computer wins: {self.comp_win}")


game = RockPaperScissors()
game.play()
