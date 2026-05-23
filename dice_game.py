"""
Sonora Tilton

IS 303-A04

Inputs:
- Player name

Processes:
- roll_rice --> have a randomly generated dice roll
- play_round --> begin the round, computer generates dice roll
- determine_winner --> determine which number is higher
- show scoreboard --> collect past games and display the total
- proper input --> ensure that the program only accepts yes/no answers

Outputs:
- display total games wins/losses with player name in f-string
"""

import random

def dice_roll():
    return random.randint(1, 6)

def play_round(dice_roll):
    computer_roll = dice_roll()
    player_roll = dice_roll()
    return player_roll, computer_roll

def determine_winner(player_roll, computer_roll):
    if player_roll > computer_roll:
        return "player"
    elif computer_roll > player_roll:
        return "computer"
    else:
        return "tie"

def show_scoreboard(results):
    player_wins = results.count("player")
    computer_wins = results.count("computer")
    ties = results.count("tie")
    print(f"---Game Results---\n{player_name}: {player_wins}\nComputer: {computer_wins}\nTie: {ties}")

def proper_input():
    valid_input = False
    while not valid_input:
        try:
            play_again = input("Play again? yes/no ").lower().strip()
            if play_again not in ["yes", "no"]:
                raise ValueError
            valid_input = True
        except ValueError:
            print("Please enter yes or no ")
    return play_again

player_name = input("What is your name? ").title()
play_again = "yes"
results = []
while play_again == "yes":
    player_roll, computer_roll = play_round(dice_roll)
    winner = determine_winner(player_roll, computer_roll)
    results.append(winner)
    print(f"{player_name} roll: {player_roll}\nComputer roll: {computer_roll}\nResult: {winner}")
    play_again = proper_input()

show_scoreboard(results)