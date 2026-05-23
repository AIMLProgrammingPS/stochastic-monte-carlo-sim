from models.player import Player
from strategies.kelly_criterion import calculate_kelly_bet

class KellyPlayer(Player):
    def __init__(self, initial_bankroll):
        super().__init__(initial_bankroll)

    def get_bet(self, cards_dealt):
        total_cards = 312
        cards_remaining = total_cards - cards_dealt
        decks_remaining = max(0.5, cards_remaining / 52)
        
        true_count = self.count / decks_remaining
        
        # Calculate raw Kelly bet
        raw_bet = calculate_kelly_bet(self.bankroll, true_count)
        
        # Apply a Table Max of $1000 for the 'Aggressive' player
        # This keeps the simulation grounded in reality
        final_bet = min(1000, max(10, round(raw_bet, -1)))
        return min(final_bet, self.bankroll)