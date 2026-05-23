import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from strategies.basic_strategy import BASIC_STRATEGY

class Player:
    def __init__(self, initial_bankroll=10000):
        self.bankroll = initial_bankroll

    def calculate_total(self, hand):
        total = sum(hand)
        aces = hand.count(11)
        while total > 21 and aces > 0:
            total -= 10
            aces -= 1
        return total

    def is_soft(self, hand):
        """Returns True if the hand contains an Ace being counted as 11."""
        total = sum(hand)
        aces = hand.count(11)
        while total > 21 and aces > 0:
            total -= 10
            aces -= 1
        return any(card == 11 for card in hand) and sum(hand) <= 21

    def decide_action(self, hand, dealer_upcard):
        total = self.calculate_total(hand)
        
        # 1. IMMEDIATE SAFETY: Stand on 21 or if we have a high hard total not in the table
        if total >= 21: return "S"
        
        col = (dealer_upcard - 2) if dealer_upcard <= 10 else 9

        # 2. Check for Split (Only on first 2 cards)
        if len(hand) == 2 and hand[0] == hand[1]:
            pair_card = hand[0]
            action = BASIC_STRATEGY["pairs"].get(pair_card, ["S"]*10)[col]
            if action == "P":
                return "P"

        # 3. Check for Soft Total
        if self.is_soft(hand):
            # If soft total is > 19, always Stand
            if total > 19: return "S"
            return BASIC_STRATEGY["soft"].get(total, ["S"]*10)[col]

        # 4. Hard Total
        # If hard total is > 17, always Stand
        if total >= 17: return "S"
        return BASIC_STRATEGY["hard"].get(total, ["H"]*10)[col]