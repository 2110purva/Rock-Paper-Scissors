import sys
import random
from enum import Enum

def rps(name="Player1"):

    game_count = 0
    player_wins=0
    python_wins=0


    def play_rps():
        nonlocal name
        nonlocal game_count
        nonlocal player_wins
        nonlocal python_wins
        
        class RPS(Enum):
            ROCK = 1
            SCISSOR = 2
            PAPER = 3

        try:
            playerchoice = int(input(
                f"\n{name},enter....\n1. Rock\n2. Scissor\n3. Paper\n\n"
            ))
        except ValueError:
            print("Please enter only numbers.")
            return play_rps

        if playerchoice not in [1, 2, 3]:
            print(f"{name},enter 1, 2 or 3")
            return play_rps

        computerchoice = random.randint(1, 3)

        print(f"{name}, you'r Choice = {RPS(playerchoice).name.title()}")
        print(f"Computer Choice = {RPS(computerchoice).name.title()}")

        def decide_winner(playerchoice,computerchoice):
            nonlocal player_wins
            nonlocal python_wins
            if playerchoice == computerchoice:
                return "Draw 🙆‍♀️"

            elif ((playerchoice == 1 and computerchoice == 3) or
                (playerchoice == 2 and computerchoice == 1) or
                (playerchoice == 3 and computerchoice == 2)):
               player_wins+=1
               return f"{name},You Win 🎉"

            else:
               python_wins+=1
               return f"{name},You Lose 😢"

        game_result=decide_winner(playerchoice,computerchoice)
        print(game_result)

        nonlocal game_count
        game_count += 1

        print(f"\nGame Count =", game_count)
        print(f"\n{name} Wins =",player_wins)
        print(f"\nComputer Wins =",python_wins)
        print(f"\nPlay Again,{name}?")


    while True:
        play_rps()

        playagain = input("\nPlay Again?\nY for Yes\nQ for Quit\n").lower()
        if playagain == "y":
            continue

        elif playagain == "q":
            print(f"Thank You For Playing Game,{name}")
            sys.exit()
        
        else:
            print("Invalid Choice! Please enter Y or Q.")

rock_paper_scissors=rps()

if __name__ == "__main__":
    import argparse

    parser=argparse.ArgumentParser(
            description="Provides a Personal Game experience"
        )

    parser.add_argument(
            '--name',metavar="name",
            required=True,help='enter the name of person playing the game'
        )
   
    args=parser.parse_args()
    
    rock_paper_scissors=rps(args.name)
    rock_paper_scissors()