from simulation.engine import MonteCarloEngine

def main():
    # Start with 5,000 hands to get a good sample size
    sim = MonteCarloEngine(num_hands=5000)
    sim.run_simulation()
    sim.export_data()
    print("Simulation complete. Check data/baseline_results.csv")

if __name__ == "__main__":
    main()