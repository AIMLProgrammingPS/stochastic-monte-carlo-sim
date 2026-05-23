class Dealer:
    def __init__(self):
        self.hand = []

    def calculate_total(self):
        """Calculates hand value, properly adjusting Aces from 11 to 1."""
        total = sum(self.hand)
        aces = self.hand.count(11)
        while total > 21 and aces > 0:
            total -= 10
            aces -= 1
        return total

    def play(self, deck):
        """
        Standard House Rules: Dealer must hit until 17.
        This implementation Stands on Soft 17.
        """
        while self.calculate_total() < 17:
            card, _ = deck.deal()
            self.hand.append(card)

    def reset(self):
        """Clears the dealer's hand for the next round."""
        self.hand = []