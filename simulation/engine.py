import pandas as pd
import os
from models.deck import Deck
from models.player import Player
from models.dealer import Dealer

class MonteCarloEngine:
    def __init__(self, num_hands=1000, initial_bankroll=10000):
        self.num_hands = num_hands
        self.deck = Deck()
        self.player = Player(initial_bankroll)
        self.dealer = Dealer()
        self.history = []

    def settle_bet(self, p_total, d_total, bet, is_blackjack=False):
        """Standard Blackjack payout logic."""
        if p_total > 21:
            return 0  # Player loses the bet already deducted
        
        if is_blackjack:
            # 3:2 Payout: Return original bet + 1.5x profit
            return bet + (bet * 1.5)
            
        if d_total > 21 or p_total > d_total:
            return bet * 2  # Win: Return original bet + 1x profit
        elif p_total == d_total:
            return bet  # Push: Return original bet (net $0)
        else:
            return 0  # Loss: get $0 back

    def run_simulation(self):
        print(f"Executing {self.num_hands} hands...")
        for i in range(self.num_hands):
            base_bet = 10
            # Step 1: Deduct initial bet
            self.player.bankroll -= base_bet
            
            # Step 2: Initial Deal
            p_hand = [self.deck.deal()[0], self.deck.deal()[0]]
            d_upcard, _ = self.deck.deal()
            # Dealer gets one upcard and one face down
            self.dealer.hand = [d_upcard, self.deck.deal()[0]]
            
            active_hands = [[p_hand, base_bet]]
            final_hands = []

            # Step 3: Player Turn (Handles Splits/Doubles/Hits)
            idx = 0
            while idx < len(active_hands):
                hand, bet = active_hands[idx]
                
                while True:
                    action = self.player.decide_action(hand, d_upcard)
                    
                    if action == "P": # SPLIT
                        self.player.bankroll -= bet # Deduct additional bet
                        card1, _ = self.deck.deal()
                        card2, _ = self.deck.deal()
                        active_hands[idx] = [[hand[0], card1], bet]
                        active_hands.append([[hand[1], card2], bet])
                        hand, bet = active_hands[idx] 
                        continue # Re-evaluate new split hand
                        
                    elif action == "H": # HIT
                        card, _ = self.deck.deal()
                        hand.append(card)
                        if self.player.calculate_total(hand) >= 21: break
                        
                    elif action == "D": # DOUBLE
                        self.player.bankroll -= bet # Deduct additional bet
                        active_hands[idx][1] *= 2 # Double the bet amount
                        card, _ = self.deck.deal()
                        hand.append(card)
                        break
                        
                    else: # STAND
                        break
                        
                final_hands.append(active_hands[idx])
                idx += 1

            # Step 4: Dealer Turn
            # Dealer only plays if at least one player hand is still alive
            any_active = any(self.player.calculate_total(h[0]) <= 21 for h in final_hands)
            if any_active:
                self.dealer.play(self.deck)
            
            # Step 5: Payouts
            d_total = self.dealer.calculate_total()
            for hand, bet in final_hands:
                p_total = self.player.calculate_total(hand)
                
                # Check for Natural Blackjack (Only possible on original 2 cards, no splits)
                is_bj = (p_total == 21 and len(hand) == 2 and len(final_hands) == 1 and d_total != 21)
                
                payout = self.settle_bet(p_total, d_total, bet, is_blackjack=is_bj)
                self.player.bankroll += payout

            # Log history
            self.history.append({"Hand": i, "Bankroll": self.player.bankroll})
            self.dealer.reset()

    def export_data(self):
        if not os.path.exists('data'):
            os.makedirs('data')
        pd.DataFrame(self.history).to_csv('data/baseline_results.csv', index=False)
        print("Data exported to data/baseline_results.csv")