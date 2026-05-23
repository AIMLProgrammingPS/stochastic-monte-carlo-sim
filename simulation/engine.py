import pandas as pd
from models.deck import Deck
from models.player import Player
from models.dealer import Dealer

class MonteCarloEngine:
    def __init__(self, num_hands=10000, initial_bankroll=10000):
        self.num_hands = num_hands
        self.deck = Deck(num_decks=6, penetration=0.75)
        self.player = Player(initial_bankroll=initial_bankroll)
        self.dealer = Dealer()
        self.history = [] # To store data for our CSV
        
    def run_simulation(self):
        print(f"Starting simulation of {self.num_hands} hands...")
        
        for i in range(self.num_hands):
            # 1. Base Bet Sizing (We will integrate Kelly here later)
            bet = 10 
            
            # 2. Deal Initial Cards
            p_card1, _ = self.deck.deal()
            d_card1, _ = self.deck.deal()
            p_card2, _ = self.deck.deal()
            d_card2, _ = self.deck.deal()
            
            self.player.hand = [p_card1, p_card2]
            self.dealer.hand = [d_card1, d_card2]
            
            # 3. Quick evaluation of logic (Placeholder for actual basic strategy loop)
            # In Phase 2, we will hook up player.decide_action() here.
            p_total = sum(self.player.hand)
            d_total = sum(self.dealer.hand)
            
            # Simplified outcome for the baseline test
            if p_total > d_total:
                self.player.bankroll += bet
                outcome = "Win"
            else:
                self.player.bankroll -= bet
                outcome = "Loss"
                
            # 4. Record Data
            self.history.append({
                "Hand": i + 1,
                "Bankroll": self.player.bankroll,
                "Outcome": outcome
            })
            
            # 5. Reset for next hand
            self.player.is_done = False
            self.dealer.reset()
            
        print("Simulation complete.")
        
    def export_data(self):
        # Convert the history list to a Pandas DataFrame and save to CSV
        df = pd.DataFrame(self.history)
        df.to_csv('data/baseline_results.csv', index=False)
        print("Data saved to data/baseline_results.csv")