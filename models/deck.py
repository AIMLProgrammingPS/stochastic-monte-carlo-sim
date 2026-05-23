import numpy as np

class Deck:
    def __init__(self, num_decks=6, penetration=0.75):
        """
        num_decks: 6 is standard for casino play.
        penetration: 0.75 means 75% of the shoe is dealt before a shuffle.
        """
        self.num_decks = num_decks
        self.penetration = penetration
        self.cut_card = int(num_decks * 52 * penetration)
        self.cards = self._generate_shoe()
        self.cards_dealt = 0

    def _generate_shoe(self):
        """Creates a shuffled shoe of 6 decks."""
        # Standard values: 2-9, four 10-value cards (10, J, Q, K), and Ace (11)
        single_deck = np.array([2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11])
        # Multiply by 4 (suits) and then by num_decks
        shoe = np.tile(single_deck, 4 * self.num_decks)
        np.random.shuffle(shoe)
        return shoe

    def deal(self):
        """Returns a card and a boolean flag indicating if a reshuffle occurred."""
        reshuffled = False
        
        # If we hit the cut card, generate a brand new shuffled shoe
        if self.cards_dealt >= self.cut_card:
            self.cards = self._generate_shoe()
            self.cards_dealt = 0
            reshuffled = True
            
        card = self.cards[self.cards_dealt]
        self.cards_dealt += 1
        return card, reshuffled