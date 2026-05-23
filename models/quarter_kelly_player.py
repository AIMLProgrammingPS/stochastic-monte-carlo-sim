from models.kelly_player import KellyPlayer

class QuarterKellyPlayer(KellyPlayer):
    def __init__(self, initial_bankroll):
        super().__init__(initial_bankroll)

    def get_bet(self, cards_dealt):
        # Get the standard Kelly bet from the parent class
        full_kelly_bet = super().get_bet(cards_dealt)
        
        # Scale to 25%
        q_bet = full_kelly_bet * 0.25
        
        # Round to nearest $10 for realism
        rounded_bet = round(q_bet, -1)
        
        # Apply Table Limits ($10 min, $500 max) 
        # AND ensure we don't bet more than we actually have
        final_bet = min(500, max(10, rounded_bet))
        return min(final_bet, self.bankroll)