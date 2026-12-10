#BeatTheDealer.py



"""This program simulates a probability game in which the user bets money and
atempts to beat the deal in a dice game. It uses three functions and imported
randomness to work."""


import random


def roll_dice(dice_roll):
    dice1 = random.randrange(1,7)
    dice2 = random.randrange(1,7)
    print(f"{dice1} and {dice2}")
    return dice1 + dice2

def player_turn(p_roll):
    print("You rolled: ", end="")
    roll = roll_dice(player_roll)
    return roll
    
def dealer_turn(d_roll):
    print("Dealer rolled: ", end="")
    roll_d = roll_dice(dealer_roll)
    return roll_d
    


print("Your starting balance is $100.\n")

total = 100

balance = 100

ans2 = "Y"

while ans2 == "Y":
    bet1 = float(input("How much money would you like to wager? Must be at least one dollar and cannot exceed total.\n"))

    print("Your turn!")

    player_roll = 0

    total_roll = 0

    if bet1 > 1:
        while total_roll <= 21:
            player_roll = player_turn(player_roll)
            total_roll += player_roll
            print(f"Your total: {total_roll}")
            if total_roll > 21:
                print("You busted!")
                break
            ans1 = input("Roll again or stay? (R/S):")
            if ans1 == "S" or ans1 == "s":
                break
            elif ans1 == "R" or ans1 == "r":
                continue
            else:
                print("Invalid input.")
   
    print()
    print("Dealer's turn!\n")

    dtotal = 0

    dealer_roll = 0

    droll = 0
    if total_roll < 22:
        while dtotal <= 21:
            droll = dealer_turn(dealer_roll)
            dtotal += droll
            print(f"Dealer's total: {dtotal}")
            if 21 >= dtotal > total_roll:
                print("Dealer wins!")
                total2 = balance - bet1
                balance -= bet1
                print(f"You lost ${bet1} and your new total is {total2}.")
                break
            if dtotal > 21:
                print("Dealer busted!")
                total3 = balance + bet1
                balance += bet1
                print(f"You won ${bet1} and your new total is {total3}")
            if dtotal == total_roll:
                print("It's a tie!")
                print(f"Your balance: {bet1}")
                balance = total
    elif total_roll >= 22:
        print("Dealer wins!")
        total2 = balance - bet1
        balance -= bet1
        print(f"You lost ${bet1} and your new total is {total2}.")
    ans2 = input("Play another round? (Y/N):")
    ans2 = ans2.upper()
    
if total_roll > 21:
    print("Dealer wins!")
    total2 = balance - bet1
    balance -= bet1
    print(f"You lost ${bet1} and your new total is {total2}.")
print("GAME OVER!")
print(f"Final balance is ${balance}")
print("Thanks for playing!")

