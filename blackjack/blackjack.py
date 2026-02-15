import random


logo = r"""
        .------.            _     _            _    _            _    
        |A_  _ |.          | |   | |          | |  (_)          | |   
        |( \/ ).-----.     | |__ | | __ _  ___| | ___  __ _  ___| | __
        | \  /|K /\  |     | '_ \| |/ _` |/ __| |/ / |/ _` |/ __| |/ /
        |  \/ | /  \ |     | |_) | | (_| | (__|   <| | (_| | (__|   < 
        `-----| \  / |     |_.__/|_|\__,_|\___|_|\_\ |\__,_|\___|_|\_\\
            |  \/ K|                            _/ |                
            `-------`                          |__/           
        """


def deal_card():
    """ Returns a random card from the deck. """
    cards = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11] #11 represents Ace, which can be 1 or 11 depending on the situation
    return random.choice(cards)

def main_game():
    print(logo)
    user_cards = []
    computer_cards = []
 
    for _ in range (2):
        user_cards.append(deal_card())
        computer_cards.append(deal_card())
    print(f" your cards = {user_cards}, score = {sum(user_cards)}")
    print(f" computer's card = {computer_cards}, score = {sum(computer_cards)}")
    if sum (user_cards) == 21:
        print("Blackjack! You win!")
    elif sum (computer_cards) == 21:
        print("Computer has Blackjack! You lose!")
    else:
        while sum(user_cards) < 21:
            HIT = input("Type 'y' to get another card, type 'n' to pass: ")
            if HIT == 'y':
                user_cards.append(deal_card())
                print(f" your cards = {user_cards}, score = {sum(user_cards)}")
            else:             break
        while sum(computer_cards) < 21:
            computer_cards.append(deal_card())
            print(f" computer's card = {computer_cards}, score = {sum(computer_cards)}")
        if sum(user_cards) > 21:
            print("You went over. You lose!")
        elif sum(computer_cards) > 21:
            print("Computer went over. You win!")
        elif sum(user_cards) > sum(computer_cards):
            print("You win!")
        elif sum(user_cards) < sum(computer_cards):
            print("You lose!")
        else:
            print("It's a draw!")

                





main_game()