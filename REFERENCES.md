# References

This document lists the primary academic sources, mathematical theories, and software tools utilized in this simulation of Blackjack betting strategies.

## Academic & Mathematical Sources

**Kelly, J. L.** "A New Interpretation of Information Rate." *Bell System Technical Journal*, vol. 35, no. 4, 1956, pp. 917-926.
> *Foundation for the Kelly Criterion used to determine optimal bet sizing based on perceived edge.*

**Thorp, Edward O.** *Beat the Dealer: A Winning Strategy for the Game of Twenty-One*. Random House, 1966.
> *The seminal work on the Hi-Lo card counting system and mathematical proof of player advantage in Blackjack.*

**Griffin, Peter A.** *The Theory of Blackjack: The Compleat Guide to the Statistical Probabilities of the Game with 21*. Huntington Press, 1999.
> *Used for verifying basic strategy tables and understanding the impact of deck penetration on player edge.*

## Software & Tools

**Gemini (Large Language Model).** Google AI, 2024, https://gemini.google.com/. Accessed May 2024.
> *Utilized for code architecture design, Monte Carlo engine optimization, and statistical debugging.*

**Harris, Charles R., et al.** "Array programming with NumPy." *Nature*, vol. 585, 2020, pp. 357–362.
> *Used for efficient numerical calculations and array handling within the simulation.*

**Hunter, John D.** "Matplotlib: A 2D Graphics Environment." *Computing in Science & Engineering*, vol. 9, no. 3, 2007, pp. 90-95.
> *Primary tool for generating the longitudinal bankroll comparison graphs.*

**The pandas development team.** "pandas-dev/pandas: Pandas 2.2.2." *Zenodo*, 2024, https://doi.org/10.5281/zenodo.10957255.
> *Used for data structuring, CSV exportation, and result analysis.*

## Simulation Parameters & Rules
The logic for this simulation assumes the following standard "Las Vegas Strip" rules:
- 6-deck shoe with 75% penetration.
- Blackjack pays 3:2.
- Dealer stands on soft 17.
- Double down allowed on any two cards.
- Splitting allowed up to 4 hands.