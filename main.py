import random
from art import logo
def deal_card():
    # Cards list: 11 represents Ace, 10 is repeated for J, Q, K
    cards = [11,2,3,4,5,6,7,8,9,10,10,10,10]
    return random.choice(cards)

# Function: Calculate the score of a hand
def calculate_score(cards):
    # Check for a Blackjack (Ace + 10 as the first two cards)
    if sum(cards) == 21 and len(cards) == 2:
        return 0   
    
    # If hand has an Ace (11) and score > 21, convert Ace from 11 → 1
    if 11 in cards and sum(cards) > 21:
        cards.remove(11)
        cards.append(1)

    return sum(cards)

# Function: Compare scores to decide winner
def compare(user_score, computer_score):

    if user_score == computer_score:
        return "Draw 🙃"
    elif computer_score == 0:
        return "Lose, opponent has Blackjack 😱"
    elif user_score == 0:
        return "Win with a Blackjack 😎"
    elif user_score > 21:
        return "You went over. You lose 😭"
    elif computer_score > 21:
        return "Opponent went over. You win 😁"
    elif user_score > computer_score:
        return "You win 😃"
    else:
        return "You lose 😤"

# Main game function

def play_game():
    # Start with empty hands
    print(logo)
    user_card = []
    computer_card = []
    is_game_over = False

    # Deal 2 cards each
    for _ in range(2):
        user_card.append(deal_card())
        computer_card.append(deal_card())

    # Keep playing until game ends
    while not is_game_over:
        # Calculate current scores
        user_score = calculate_score(user_card)
        computer_score = calculate_score(computer_card)

        # Show player's cards and computer's first card
        print(f"Your cards: {user_card}, current score: {user_score}")
        print(f"Computer's first card: {computer_card[0]}")

        # End game if someone has Blackjack or user goes over 21
        if user_score == 0 or computer_score == 0 or user_score > 21:
            is_game_over = True
            
        else:
            # Ask player if they want another card
            user_should_deal = input("Type 'y' to get another card, 'n' to pass: ")
            
            if user_should_deal == "y":
                user_card.append(deal_card())  
            
            else:
                is_game_over = True

    # Computer draws cards until score >= 17 (dealer rule)
    while computer_score != 0 and computer_score < 17:
        computer_card.append(deal_card())
        computer_score = calculate_score(computer_card)

    # Show final results
    print(f"Your final hand: {user_card}, final score: {user_score}")
    print(f"Computer's final hand: {computer_card}, final score: {computer_score}")
    print(compare(user_score, computer_score))  

# Game loop: keeps running until user says 'n'

while input("Do you want to play a game of Blackjack? Type 'y' or 'n': ") == "y":
    play_game()
