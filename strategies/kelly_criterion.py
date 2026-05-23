def calculate_kelly_bet(bankroll, true_count, min_bet=10, multiplier=0.5):
    """
    Calculates the dollar amount to bet based on the Kelly Criterion.
    multiplier: 0.5 for Half-Kelly, 0.25 for Quarter-Kelly.
    """
    # 1. Calculate the Edge
    # Most simulators use: (True Count - 1) * 0.5% 
    # This ensures we only scale up when we actually have the lead.
    edge = (true_count - 1) * 0.005
    
    # 2. If edge is 0 or negative, stick to the minimum
    if edge <= 0:
        return min_bet

    # 3. Kelly Formula: f* = edge / variance
    # In Blackjack, variance is roughly 1.15 (due to doubles/splits)
    # We use the multiplier to reduce risk of ruin.
    f_star = (edge / 1.15) * multiplier
    
    bet_amount = bankroll * f_star
    
    # Return the bet, rounded to nearest 10, capped by bankroll
    final_bet = max(min_bet, round(bet_amount, -1))
    return min(final_bet, bankroll)