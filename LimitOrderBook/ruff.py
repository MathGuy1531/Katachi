

"""A limit order book is a record of all outstanding buy and sell limit orders for a security, organized by price and time priority, used to facilitate transparent and efficient trading."""

# import json
# import os


# HISTORY_FILE = "history.json"


# if os.path.exists(HISTORY_FILE):
#     with open(HISTORY_FILE, "r") as file:
#         data = json.load(file)
#         history_bet = data.get("history_bet", [])
#         history_sell = data.get("history_sell", [])
# else:
#     history_bet = []
#     history_sell = []

# asset1 = "land"

# def save_history():
#     """Save buy and sell history to JSON file."""
#     with open(HISTORY_FILE, "w") as file:
#         json.dump({
#             "history_bet": history_bet,
#             "history_sell": history_sell
#         }, file, indent=4)

# def Bet():
#     while True:
#         buy = int(input("Place a bet for asset (0 to exit): "))
#         if buy > 0:
#             history_bet.append(buy)
#         else:
#             print("Welcome")
#             if history_bet:
#                 highest = max(history_bet)
#                 print("The highest bet is:", highest)
#             print("Bet history:", history_bet)
#             save_history()
#             break

# def Sell():
#     while True:
#         sell = int(input("Sell your asset (0 to exit): "))
#         if sell > 0:
#             history_sell.append(sell)
#         else:
#             print("Welcome")
#             if history_sell:
#                 highest = max(history_sell)  # You might want min() for lowest price
#                 print("The highest sell price is:", highest)
#             print("Sell history:", history_sell)
#             save_history()
#             break

# mode = int(input("(1) for bid, (2) for sell: "))

# if mode == 1:
#     Bet()
# else:
#     Sell()
 

# Buyer_history = {}
# Seller_history = {}

# def Buyers():
#     price = int(input("your price: "))
#     quantity = int(input("How much quantity: "))
#     Buyer_history[price]=quantity


# def Sellers():
#     price = int(input("your price: "))
#     quantity = int(input("How much quantity: "))
#     Seller_history[price]=quantity


# Mode = int(input("(1)buy (2)sell (0)exit"))

# while True:
#     if Mode == 1:
#         Buyers()
#         Mode = int(input("(1)buy (2)sell (0)exit"))
#         print(Buyer_history)
#     elif Mode == 2:
#         Sellers()
#         Mode = int(input("(1)buy (2)sell (0)exit"))
#         print(Seller_history)
#     else:
#         break





import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import time
import random

class VisualOrderBook:
    def __init__(self):
        # We store orders in dictionaries: {price: quantity}
        self.bids = {}
        self.asks = {}
        self.trades = [] # List of dicts for Pandas history

    def add_order(self, side, price, qty):
        if side == 'buy':
            self.bids[price] = self.bids.get(price, 0) + qty
        else:
            self.asks[price] = self.asks.get(price, 0) + qty
        self.match_engine()

    def match_engine(self):
        while self.bids and self.asks:
            best_bid = max(self.bids.keys())
            best_ask = min(self.asks.keys())

            if best_bid >= best_ask:
                qty_to_trade = min(self.bids[best_bid], self.asks[best_ask])
                
                # Record trade for Pandas
                self.trades.append({
                    'timestamp': pd.Timestamp.now(),
                    'price': best_ask,
                    'qty': qty_to_trade
                })

                self.bids[best_bid] -= qty_to_trade
                self.asks[best_ask] -= qty_to_trade

                if self.bids[best_bid] == 0: del self.bids[best_bid]
                if self.asks[best_ask] == 0: del self.asks[best_ask]
            else:
                break

    def get_book_dfs(self):
        """ Returns the book as two Pandas DataFrames """
        # Bids DataFrame
        df_bids = pd.DataFrame(list(self.bids.items()), columns=['Price', 'Qty']).sort_values('Price', ascending=False)
        # Asks DataFrame
        df_asks = pd.DataFrame(list(self.asks.items()), columns=['Price', 'Qty']).sort_values('Price', ascending=True)
        return df_bids, df_asks

    def plot_depth(self):
        """ Generates a Market Depth Chart using NumPy and Matplotlib """
        df_bids, df_asks = self.get_book_dfs()

        if df_bids.empty or df_asks.empty:
            print("Not enough data to plot.")
            return

        # Use NumPy to calculate Cumulative Quantity (Depth)
        df_bids = df_bids.sort_values('Price', ascending=False)
        df_bids['CumQty'] = np.cumsum(df_bids['Qty'])

        df_asks = df_asks.sort_values('Price', ascending=True)
        df_asks['CumQty'] = np.cumsum(df_asks['Qty'])

        # Plotting
        plt.figure(figsize=(10, 5))
        
        # Fill Bids (Green)
        plt.fill_between(df_bids['Price'], df_bids['CumQty'], color='green', alpha=0.3, label='Bids (Demand)')
        plt.step(df_bids['Price'], df_bids['CumQty'], color='green')

        # Fill Asks (Red)
        plt.fill_between(df_asks['Price'], df_asks['CumQty'], color='red', alpha=0.3, label='Asks (Supply)')
        plt.step(df_asks['Price'], df_asks['CumQty'], color='red')

        plt.title("Market Depth Chart")
        plt.xlabel("Price")
        plt.ylabel("Cumulative Quantity")
        plt.legend()
        plt.grid(True, linestyle='--', alpha=0.6)
        plt.show()

# --- Simulation ---
market = VisualOrderBook()

# 1. Generate random liquidity (orders that don't match yet)
print("Generating liquidity...")
for _ in range(50):
    # Sellers ask for 110-150
    market.add_order('sell', random.randint(110, 150), random.randint(5, 20))
    # Buyers offer 50-100
    market.add_order('buy', random.randint(50, 100), random.randint(5, 20))

# 2. Add an order that causes a series of trades
print("Adding a massive market-clearing buy order...")
market.add_order('buy', 125, 150) # This will eat all sells from 110 up to 125

# 3. Use Pandas to look at the trade history
if market.trades:
    trades_df = pd.DataFrame(market.trades)
    print("\n--- RECENT TRADES (Pandas DataFrame) ---")
    print(trades_df.tail())

# 4. Display the visual depth chart
market.plot_depth()