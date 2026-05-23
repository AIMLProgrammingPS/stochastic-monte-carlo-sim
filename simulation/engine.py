import pandas as pd
import os
from models.deck import Deck
from models.player import Player
from models.dealer import Dealer

class MonteCarloEngine:
    def __init__(self, num_hands=1000, player=None):
        self.num_hands = num_hands
        self.deck = Deck()
        self.dealer = Dealer()
        self.history = []
        # If no player is passed, we create a default one
        self.player = player if player else Player(initial_bankroll=10000)

    def _deal_card(self):
        """Helper to deal a card and ensure the player 'sees' it for the count."""
        card, reshuffled = self.deck.deal()
        self.player.track_card(card)
        return card

    def settle_bet(self, p_total, d_total, bet, is_blackjack=False):
        if p_total > 21:
            return 0
        if is_blackjack:
            return bet + (bet * 1.5)
        if d_total > 21 or p_total > d_total:
            return bet * 2
        elif p_total == d_total:
            return bet
        else:
            return 0

    def run_simulation(self):
        print(f"Executing {self.num_hands:,} hands...")
        for i in range(self.num_hands):
            # PROGRESS TRACKER: Every 10% of the way
            if i > 0 and i % (self.num_hands // 10) == 0:
                print(f"--- { (i / self.num_hands) * 100:.0f}% Complete ({i:,} hands) ---")

            # BANKRUPTCY GUARD: Stop if the player is broke
            if self.player.bankroll <= 0:
                print(f"Simulation ended early: Player went bankrupt at hand {i:,}")
                # Fill remaining history with $0 to keep the CSV length consistent
                for j in range(i, self.num_hands):
                    self.history.append({"Hand": j, "Bankroll": 0})
                break

            # DYNAMIC BETTING
            if hasattr(self.player, 'get_bet'):
                base_bet = self.player.get_bet(self.deck.cards_dealt)
            else:
                base_bet = 10
            
            # Ensure player doesn't bet more than they have left
            base_bet = min(base_bet, self.player.bankroll)
            self.player.bankroll -= base_bet
            
            # Initial Deal
            p_hand = [self._deal_card(), self._deal_card()]
            d_upcard = self._deal_card()
            self.dealer.hand = [d_upcard, self._deal_card()]
            
            active_hands = [[p_hand, base_bet]]
            final_hands = []

            # Player Turn
            idx = 0
            while idx < len(active_hands):
                hand, bet = active_hands[idx]
                while True:
                    action = self.player.decide_action(hand, d_upcard)
                    if action == "P":
                        self.player.bankroll -= bet
                        active_hands[idx] = [[hand[0], self._deal_card()], bet]
                        active_hands.append([[hand[1], self._deal_card()], bet])
                        hand, bet = active_hands[idx]
                        continue
                    elif action == "H":
                        hand.append(self._deal_card())
                        if self.player.calculate_total(hand) >= 21: break
                    elif action == "D":
                        self.player.bankroll -= bet
                        active_hands[idx][1] *= 2
                        hand.append(self._deal_card())
                        break
                    else: break
                final_hands.append(active_hands[idx])
                idx += 1

            # Dealer Turn
            any_active = any(self.player.calculate_total(h[0]) <= 21 for h in final_hands)
            if any_active:
                while self.dealer.calculate_total() < 17:
                    self.dealer.hand.append(self._deal_card())
            
            # Payouts
            d_total = self.dealer.calculate_total()
            for hand, bet in final_hands:
                p_total = self.player.calculate_total(hand)
                is_bj = (p_total == 21 and len(hand) == 2 and len(final_hands) == 1 and d_total != 21)
                payout = self.settle_bet(p_total, d_total, bet, is_blackjack=is_bj)
                self.player.bankroll += payout

            self.history.append({"Hand": i, "Bankroll": self.player.bankroll})
            self.dealer.reset()

    def export_data(self, filename='data/baseline_results.csv'):
        if not os.path.exists('data'):
            os.makedirs('data')
        pd.DataFrame(self.history).to_csv(filename, index=False)
        print(f"Data exported to {filename}")