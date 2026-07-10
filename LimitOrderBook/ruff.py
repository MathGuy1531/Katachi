

"""A limit order book is a record of all outstanding buy and sell limit orders for a security, organized by price and time priority, used to facilitate transparent and efficient trading."""

import json
import os


HISTORY_FILE = "history.json"


if os.path.exists(HISTORY_FILE):
    with open(HISTORY_FILE, "r") as file:
        data = json.load(file)
        history_bet = data.get("history_bet", [])
        history_sell = data.get("history_sell", [])
else:
    history_bet = []
    history_sell = []

asset1 = "land"

def save_history():
    """Save buy and sell history to JSON file."""
    with open(HISTORY_FILE, "w") as file:
        json.dump({
            "history_bet": history_bet,
            "history_sell": history_sell
        }, file, indent=4)

def Bet():
    while True:
        buy = int(input("Place a bet for asset (0 to exit): "))
        if buy > 0:
            history_bet.append(buy)
        else:
            print("Welcome")
            if history_bet:
                highest = max(history_bet)
                print("The highest bet is:", highest)
            print("Bet history:", history_bet)
            save_history()
            break

def Sell():
    while True:
        sell = int(input("Sell your asset (0 to exit): "))
        if sell > 0:
            history_sell.append(sell)
        else:
            print("Welcome")
            if history_sell:
                highest = max(history_sell)  # You might want min() for lowest price
                print("The highest sell price is:", highest)
            print("Sell history:", history_sell)
            save_history()
            break

mode = int(input("(1) for bid, (2) for sell: "))

if mode == 1:
    Bet()
else:
    Sell()















