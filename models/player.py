import sys
import os
# This ensures the script can find the strategies folder if run directly
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from strategies.basic_strategy import BASIC_STRATEGY

class Player:
    def __init__(self, initial_bankroll=10000):
        self.bankroll = initial_bankroll
        self.count = 0  # Running count for Hi-Lo card counting

    def track_card(self, card_value):
        """Updates the running count using the Hi-Lo system."""
        # 2-6 are +1
        if 2 <= card_value <= 6:
            self.count += 1
        # 10, J, Q, K, and Ace (11) are -1
        elif card_value >= 10:
            self.count -= 1
        # 7, 8, 9 are neutral (0), so we do nothing

    def calculate_total(self, hand):
        """Calculates the best possible score for a hand."""
        total = sum(hand)
        aces = hand.count(11)
        while total > 21 and aces > 0:
            total -= 10
            aces -= 1
        return total

    def is_soft(self, hand):
        """
        Returns True if the hand contains an Ace being counted as 11.
        A hand is soft if you can drop 10 points (turn an Ace to 1) 
        and still be in the game.
        """
        total = sum(hand)
        aces = hand.count(11)
        # If we have at least one Ace and the 'natural' sum is <= 21, it's soft.
        # If the sum is > 21, we check if we can still keep one Ace as an 11.
        while total > 21 and aces > 0:
            total -= 10
            aces -= 1
        
        # If we have any aces left that are still being valued as 11
        return aces > 0

    def decide_action(self, hand, dealer_upcard):
        total = self.calculate_total(hand)
        
        # 1. IMMEDIATE SAFETY: Stand on 21 or high hard totals not in the table
        if total >= 21: return "S"
        
        # Dealer Ace is represented as 11, so col index becomes 9
        col = (dealer_upcard - 2) if dealer_upcard <= 10 else 9

        # 2. Check for Split (Only on first 2 cards)
        if len(hand) == 2 and hand[0] == hand[1]:
            pair_card = hand[0]
            action = BASIC_STRATEGY["pairs"].get(pair_card, ["S"]*10)[col]
            if action == "P":
                return "P"

        # 3. Check for Soft Total
        if self.is_soft(hand):
            if total > 19: return "S"
            return BASIC_STRATEGY["soft"].get(total, ["S"]*10)[col]

        # 4. Hard Total
        if total >= 17: return "S"
        return BASIC_STRATEGY["hard"].get(total, ["H"]*10)[col]