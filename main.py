from simulation.engine import MonteCarloEngine

def main():
    print("--- Initializing Stochastic Monte Carlo Engine ---")
    
    # Initialize the simulation with 1,000 hands for testing
    # We will scale this to 1,000,000+ once the logic is perfect.
    sim = MonteCarloEngine(num_hands=1000)
    
    # Run the math
    sim.run_simulation()
    
    # Save the output
    sim.export_data()
    
    print("--- Process Terminated Successfully ---")

if __name__ == "__main__":
    main()