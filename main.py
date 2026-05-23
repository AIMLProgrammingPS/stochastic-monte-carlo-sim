from simulation.engine import MonteCarloEngine
from models.player import Player
from models.kelly_player import KellyPlayer
from models.quarter_kelly_player import QuarterKellyPlayer

def run_experiment():
    # 2,000 hands = A high-volume "Casino Weekend"
    num_hands = 2000
    start_cash = 10000

    print(f"--- Starting Realistic Research Simulation ---")
    print(f"Sample Size: {num_hands} hands per strategy")
    print(f"Initial Bankroll: ${start_cash:,}")
    print("-" * 45)

    # 1. Baseline: The Control Group (Flat $10 Betting)
    print("Simulating Baseline...")
    p1 = Player(start_cash)
    engine1 = MonteCarloEngine(num_hands=num_hands, player=p1)
    engine1.run_simulation()
    engine1.export_data('data/baseline_results.csv')

    # 2. Full Kelly: The High-Risk Group
    print("Simulating Full Kelly...")
    p2 = KellyPlayer(start_cash)
    engine2 = MonteCarloEngine(num_hands=num_hands, player=p2)
    engine2.run_simulation()
    engine2.export_data('data/kelly_results.csv')

    # 3. Quarter Kelly: The Optimized Strategy
    print("Simulating Quarter Kelly...")
    p3 = QuarterKellyPlayer(start_cash)
    engine3 = MonteCarloEngine(num_hands=num_hands, player=p3)
    engine3.run_simulation()
    engine3.export_data('data/quarter_kelly_results.csv')

    print("-" * 45)
    print("Experiment Complete. Run visualize_results.py to view the comparison.")

if __name__ == "__main__":
    run_experiment()