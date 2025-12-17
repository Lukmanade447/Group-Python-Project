import random
import pandas as pd
import numpy as np

# Minimal Card and Hand logic (self-contained)
# Define card suits and rank values
suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
ranks = {
    '2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7,
    '8': 8, '9': 9, '10': 10,
    'Jack': 10, 'Queen': 10, 'King': 10, 'Ace': 11
}

# Represents a single card
class Card:
    def __init__(self, rank, suit):
        self.rank = rank
        self.total = ranks[rank]

# Represents a shoe of multiple decks (default 6), reshuffles when fewer than 100 cards are left
class Shoe:
    def __init__(self, num_decks=6):
        self.num_decks = num_decks
        self.shuffle()

    def shuffle(self):
        self.cards = [Card(rank, suit) for rank in ranks for suit in suits] * self.num_decks
        random.shuffle(self.cards)

    def deal(self):
        if len(self.cards) < 100:
            self.shuffle()
        return self.cards.pop()

# Represents a Blackjack hand for either player or dealer
class Hand:
    def __init__(self):
        self.cards = []

    # Adds a card to the hand
    def add_card(self, card):
        self.cards.append(card)

    # Calculates all possible values of a hand considering Aces as 1 or 11
    def all_possible_values(self):
        total = [0]
        for card in self.cards:
            if card.rank == 'Ace':
                new_totals = []
                for t in total:
                    new_totals.extend([t + 1, t + 11])
                total = new_totals
            else:
                for i in range(len(total)):
                    total[i] += card.total
        return set(total)

    # Returns the best valid hand total <= 21; otherwise returns the smallest total (bust)
    def total(self):
        valid = [v for v in self.all_possible_values() if v <= 21]
        return max(valid) if valid else min(self.all_possible_values())

    # Checks if all hand totals are over 21 (busted)
    def bust(self):
        return all(v > 21 for v in self.all_possible_values())

# Dealer draws cards until reaching at least 17  -------# Dealer logic (silent)
def dealer_logic(dealer_hand, shoe):
    while dealer_hand.total() < 17:
        dealer_hand.add_card(shoe.deal())

# Determines the outcome of the game:  -------# Outcome logic (silent)
# -1: player loses, 1: player wins, 0: draw
def hand_outcome(player_hand, dealer_hand):
    if player_hand.bust():
        return -1
    elif dealer_hand.bust():
        return 1
    elif player_hand.total() > dealer_hand.total():
        return 1
    elif player_hand.total() < dealer_hand.total():
        return -1
    else:
        return 0

# Simulates 100,000 games for each starting hand value from 4 to 21
# Tracks win/loss/draw percentages for both "hit" and "stand" actions
def simulate_game():
    shoe = Shoe()
    total_simulations = 100000

    # Initialize result arrays (index 0 = player total of 4, index 17 = total of 21) #Source Chatgpt
    hit_win = np.zeros(18)
    hit_loss = np.zeros(18)
    hit_draw = np.zeros(18)
    stand_win = np.zeros(18)
    stand_loss = np.zeros(18)
    stand_draw = np.zeros(18)

    for player_start_value in range(4, 22):  # player hand totals from 4 to 21
        for _ in range(total_simulations):
            player_hand = Hand()
            dealer_hand = Hand()

            # Ensure the player's initial two cards total to the desired starting value
            while player_hand.total() != player_start_value:
                player_hand = Hand()
                player_hand.add_card(shoe.deal())
                player_hand.add_card(shoe.deal())

            dealer_hand.add_card(shoe.deal())
            dealer_hand.add_card(shoe.deal())

            # Randomly choose to "hit" or "stand", unless already at 21
            choice = random.choice(['hit', 'stand']) if player_hand.total() < 21 else 'stand'

            if choice == 'hit':
                player_hand.add_card(shoe.deal())

            dealer_logic(dealer_hand, shoe)
            outcome = hand_outcome(player_hand, dealer_hand)

            index = player_start_value - 4
            # Update outcome stats
            if outcome == 1:
                (hit_win if choice == 'hit' else stand_win)[index] += 1
            elif outcome == -1:
                (hit_loss if choice == 'hit' else stand_loss)[index] += 1
            else:
                (hit_draw if choice == 'hit' else stand_draw)[index] += 1

    # Calculate percentage results
    hit_win_percentage = (hit_win / total_simulations) * 100
    hit_loss_percentage = (hit_loss / total_simulations) * 100
    hit_draw_percentage = (hit_draw / total_simulations) * 100
    stand_win_percentage = (stand_win / total_simulations) * 100
    stand_loss_percentage = (stand_loss / total_simulations) * 100
    stand_draw_percentage = (stand_draw / total_simulations) * 100

    # Compile data into DataFrame
    player_start_values = list(range(4, 22))
    results_data = {
        'Player Start Value': player_start_values,
        'Hit Win (%)': hit_win_percentage,
        'Hit Loss (%)': hit_loss_percentage,
        'Hit Draw (%)': hit_draw_percentage,
        'Stand Win (%)': stand_win_percentage,
        'Stand Loss (%)': stand_loss_percentage,
        'Stand Draw (%)': stand_draw_percentage
    }

    df = pd.DataFrame(results_data)
    df.to_csv('blackjack_simulation_new_result.csv', index=False)
    print("Simulation results exported to 'blackjack_simulation_new_result.csv'")
    return df

# Main function to run the simulation and print a summary table
def main():
    df = simulate_game()
    print("\n Simulation Summary:\n")
    print(df.to_string(index=False, formatters={col: '{:.2f}'.format for col in df.columns if col != 'Player Start Value'}))

# Entry point
if __name__ == '__main__':
    main()