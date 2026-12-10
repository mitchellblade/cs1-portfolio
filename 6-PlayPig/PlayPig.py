#PlayPig.py


"""This program takes an amount of users and plays a game with them. The first
user to reach 100 points rolling 2 six-sided dice, without rolling two ones,
wins the game! Rolling 2 sixes yields 24 points instead of 12. It uses lists
 and multiple functions."""


import random


def roll_dice(dice_roll):
    
    dice1 = random.randrange(1,7)
    dice2 = random.randrange(1,7)
    if dice2 + dice1 == 12:
        dice1 + dice2 == 24
        print(f"{dice1} and a {dice2}. Double sixes! Points earned: 24 ")
        return 24
    if dice2 + dice1 == 2:
        print(f"{dice1} and a {dice2}. You Lose!")
        return 0
    if dice2 + dice1 != 12 or dice2 + dice1 != 2:
        total2 = dice1 + dice2
        print(f"{dice1} and a {dice2}. Points earned: {total2}")
    return dice1 + dice2

def play_pig(p_roll):
    print("You rolled a ", end="")
    roll = roll_dice(dice_total)
    return roll



print("Welcome to PlayPig!")

counter = int(input("How many players?"))

counter1 = counter
counter2 = counter
start = 1

players = []

while counter1 != 0:
    player = input(f"Enter player {start} name:")
    players += [player]
    counter1 -= 1
    start += 1

name = 0

winner_name = ""



while name < counter:
    print()
    print(f"{players[name]}, it's your turn!")
    result = input("Press ENTER to roll or type STOP:")
    result = result.upper()
    player_rolls = []
    while result != "STOP" and name < counter:
            
    
        total = 0
            
        dice_total = 0
            
        points = []
            
        while total < 100:
            dice_total = play_pig(dice_total)
            if dice_total == 0:
                points = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
                break
            total += dice_total
            points += [dice_total]
            if total >= 100:
                print(f"Your total is {total}. You reached 100!")
                winner_name = players[name]
                break
            if total < 100:
                print(f"Your total is {total}.")
            result = input("Press ENTER to roll or type STOP:")
            result = result.upper()
            if result == "STOP":
                break
        player_rolls.append(points)
        name += 1
        if name == counter:
            break
        print()
        print(f"{players[name]}, it's your turn!")
        
        result = input("Press ENTER to roll or type STOP:")
        result = result.upper() 
            
            
        

name1 = 0
winner = []

print("RESULTS:")
for number in range(len(players)):
    winner += [len(points)]
    print(f"{players[name1]}: {player_rolls[name1]}")
    name1 += 1

win = min(winner)
    


 
print(f"The winner is {winner_name} in {win} rolls.")


