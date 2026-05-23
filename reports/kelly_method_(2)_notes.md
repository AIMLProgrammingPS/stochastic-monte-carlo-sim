# Comprehensive Strategy Analysis: Survival vs. Growth

## 1. Executive Summary
This analysis compares three distinct betting methodologies—Baseline (Flat), Full Kelly, and Quarter Kelly—across two specific timescales: a "Session" scale (2,000 hands) and a "Longitudinal" scale (1,000,000 hands). 

## 2. Results Comparison Table
| Metric | Baseline (Control) | Full Kelly | Quarter Kelly (Optimized) |
| :--- | :--- | :--- | :--- |
| **Session Profit (2k hands)** | -$745.00 | -$145.00 | **+$330.00** |
| **Max Survival (1M hands)** | **~300,000 hands** | ~12,000 hands | ~45,000 hands |
| **Risk Profile** | Negligible | Critical | Moderate |
| **Strategy Goal** | Loss Mitigation | Max Growth | Balanced Growth |

## 3. Key Findings

### A. The Duration Paradox
The Baseline strategy exhibits the highest survival length. This is mathematically attributed to the low Bet-to-Bankroll ratio ($10:$10,000). While it outlives the experimental groups, it is a "negative expectancy" model, meaning it is guaranteed to reach zero given enough time.

### B. Variance Suppression via Fractional Kelly
The Quarter Kelly strategy outperformed Full Kelly in the session trial. While Full Kelly is mathematically "optimal" for infinite bankrolls, in a finite $10,000$ system, the volatility of Full Kelly leads to "over-betting." Quarter Kelly suppresses this variance, allowing the card-counting edge to manifest without triggering a bankruptcy event.



## 4. Scientific Limitations
To maintain academic rigor, the following limitations of this model must be noted:
1. **Perfect Execution:** The model assumes the player never makes a "playing error" (Basic Strategy is followed 100% correctly).
2. **Table Constraints:** While a $500 max bet was implemented in the final version, real-world "crowding" and "heat" (casino detection) are not modeled.
3. **Infinite Deck Reshuffling:** The simulation uses a