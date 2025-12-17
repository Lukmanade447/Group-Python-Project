from Blackjack import Shoe
from Blackjack import Hand

# dealer turn logic, makes the dealer hit until > 17 and prints final total
def dealer_logic(dealer_hand, shoe):
    print(f"Dealer's hand: {dealer_hand.display()}")
    while dealer_hand.total() < 17:
        dealer_hand.add_card(shoe.deal())
        print(f'Dealer draws a {dealer_hand.cards[-1].display()}')
    print(f"Dealer's hand: {dealer_hand.display()} (Their total: {dealer_hand.total()})")

# determines outcome of the game and prints whether you win, push, or bust
def hand_outcome (player_hand, dealer_hand):
    if dealer_hand.bust() or player_hand.total() > dealer_hand.total():
        print("Winner winner chicken dinner!")
        return 1
    elif player_hand.total() == dealer_hand.total():
        print("We've got a push! Nothing lost, nothing gained.")
        return 0
    else:
        print("You lose :( Maybe next time?")
        return -1

# game logic
def game():
    shoe = Shoe()
    money = 0

# Main game, represents one round
    while True:
        print(f'\nNew hand, current money: ${money}')
# creates hands, then deals cards to hands from shoe
        player_hand = Hand()
        dealer_hand = Hand()

        player_hand.add_card(shoe.deal())
        player_hand.add_card(shoe.deal())
        dealer_hand.add_card(shoe.deal())
        dealer_hand.add_card(shoe.deal())

        print(f'Your hand: {player_hand.display()} (total: {player_hand.total()})')
        print(f"Dealer shows: {dealer_hand.cards[0].display()}")

# While loop to check for blackjack, then give player options to hit or stand
        while player_hand.total() < 21:
            choice = input("Would you like to hit (h), or stand (s)? ")
            if choice == 'h' or choice == 'H':
                player_hand.add_card(shoe.deal())
                print(f'You drew: {player_hand.cards[-1].display()}')
                print(f'Your hand: {player_hand.display()} (total: {player_hand.total()})')
                if player_hand.bust():
                    print("Bust :(")
                    money -= 1
                    break
            elif choice == 's' or choice == 'S':
                break

# If the player eventually stands before busting, this checks player's hand against dealer's
        if not player_hand.bust():
            dealer_logic(dealer_hand, shoe)
            hand_played_outcome = hand_outcome (player_hand, dealer_hand)
            money += hand_played_outcome

# Play again check
        cont = input("Would you like to play again? (y/n): ").lower()
        if cont not in ['y', 'yes']:
            print(f'Final Winnings: ${money}')
            break