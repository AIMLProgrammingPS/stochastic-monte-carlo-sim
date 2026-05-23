# A Stochastic Analysis of Capital Allocation in Non-Independent Bernoulli Trials
## A Monte Carlo Approach to the Kelly Criterion and Risk of Ruin

**Researcher:** Pranav Singhal (USAJMO Qualifier, Python Programming National Champion)
**Mentor:** Pending (Academic/CS Research Track)
**Status:** Phase 1: Engine Architecture & Vectorization
**Tech Stack:** Python 3.11, NumPy, Pandas, Matplotlib, Seaborn

---

### Project Overview
This research project utilizes high-performance computational modeling to analyze the variance of capital growth within non-independent probability environments. While most betting models assume independent trials (like coin flips), this engine simulates the "memory" of a card-deck system where the removal of elements shifts the underlying probability distribution. **This repository contains the source code and raw data for a study on Blackjack betting volatility. For a detailed breakdown of the mathematical results, see full_analysis.md.**

The goal is to quantify the efficiency of the **Kelly Criterion** as a fractional betting strategy when faced with high volatility and shifting expected values (EV).

### Research Objectives
1. **Stochastic Modeling:** Simulate $10^6+$ hands to observe the law of large numbers in a complex, multi-variable environment.
2. **Strategy Optimization:** Compare "Fixed-Wager" vs. "Fractional Kelly" betting models.
3. **Risk of Ruin:** Identify the specific thresholds where variance (Standard Deviation) overcomes a positive expected value.
4. **Computational Efficiency:** Optimize simulation runtimes using **NumPy vectorized operations** to leverage ARM-based hardware (Apple M4).

### Mathematical Framework
The core of the simulation relies on the Kelly Criterion formula to determine optimal bet sizing:

$$f^* = \frac{bp - q}{b}$$

Where:
- $f^*$ is the fraction of the current bankroll to wager.
- $b$ is the net odds received on the wager ($b$ to 1).
- $p$ is the probability of winning.
- $q$ is the probability of losing ($1-p$).

### Repository Structure
* `/models`: Core logic for `Deck`, `Player`, and `Dealer` objects.
* `/simulation`: The Monte Carlo engine and iteration handlers.
* `/strategies`: Mathematical logic for the Kelly Criterion and Basic Strategy lookup tables.
* `/notebooks`: Data analysis, Seaborn heatmaps, and equity curve visualizations.
* `/paper`: Drafts for submission to the **Journal of Emerging Investigators (JEI)**.

### Getting Started
1. Clone the repository: `git clone https://github.com/AIMLProgrammingPS/stochastic-monte-carlo-sim.git`
2. Install dependencies: `pip install -r requirements.txt`
3. Run the baseline simulation: `python main.py`

---
*This project is being developed for submission to the Journal of Emerging Investigators. All code is licensed under the MIT License.*
