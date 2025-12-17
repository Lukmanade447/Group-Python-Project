import random

# Define suits and ranks
suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
ranks = {
    '2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7,
    '8': 8, '9': 9, '10': 10,
    'Jack': 10, 'Queen': 10, 'King': 10, 'Ace': 11
}

# Card class, creates an instance of a card to be used in Shoe class
class Card:
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit
        self.total = ranks[rank]

    def display(self):
        return f'{self.rank} of {self.suit}'


# Shoe class, uses Card class to create a shoe of 6 decks
class Shoe:
    def __init__(self, num_decks=6):
        self.num_decks = num_decks
        self.cards = []
        self.shuffle()

    def shuffle(self):
        self.cards = [Card(rank, suit) for rank in ranks for suit in suits] * self.num_decks
        random.shuffle(self.cards)

    def deal(self):
        if len(self.cards) < 100:
            self.shuffle()
        return self.cards.pop()


# Hand class, deals hand for player and dealer
class Hand:
    def __init__(self):
        self.cards = []

# adds card to hand
    def add_card(self, card):
        self.cards.append(card)

# Checks all possible value totals for hand, including logic for aces to be a 1 or 11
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

# Checks for valid totals and compares them to be used in Game for declaring winner of hand
    def total(self):
        valid_totals = [value for value in self.all_possible_values() if value <= 21]
        return max(valid_totals) if valid_totals else min(self.all_possible_values())

# Checks for Blackjack upon dealing of hand
    def blackjack(self):
        return len(self.cards) == 2 and self.total() == 21

# Checks for bust if players total goes above 21
    def bust(self):
        return all(hand > 21 for hand in self.all_possible_values())

# Displays hand
    def display(self):
        return ', '.join(card.display() for card in self.cards)
