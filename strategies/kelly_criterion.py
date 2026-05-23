def calculate_kelly_fraction(b, p):
    """
    Calculates the optimal fraction of a bankroll to bet.
    
    Parameters:
    b (float): Net odds received on the wager (e.g., 1 for even money, 1.5 for Blackjack).
    p (float): Probability of winning the hand (dynamically calculated in advanced versions).
    
    Returns:
    float: The fraction of the bankroll to wager (f*).
    """
    q = 1 - p
    
    # The Kelly Formula
    f_star = (b * p - q) / b
    
    # We only want to bet when we have an edge. No negative bets.
    return max(0, f_star)