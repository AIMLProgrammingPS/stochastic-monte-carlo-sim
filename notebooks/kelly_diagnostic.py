import pandas as pd
import numpy as np
import os

def analyze_kelly_logic():
    file_path = 'data/kelly_results.csv'
    
    if not os.path.exists(file_path):
        print("Error: kelly_results.csv not found. Run main.py first.")
        return

    df = pd.read_csv(file_path)
    
    # 1. Basic Financials
    initial_bankroll = 10000
    final_bankroll = df['Bankroll'].iloc[-1]
    total_return = ((final_bankroll - initial_bankroll) / initial_bankroll) * 100
    
    # 2. Performance Metrics
    # Note: To get 'Bets', we calculate the difference in bankroll before payouts
    # For a more accurate look, we'll look at the volatility (Standard Deviation)
    bankroll_diff = df['Bankroll'].diff().dropna()
    volatility = bankroll_diff.std()

    print("--- KELLY STRATEGY DIAGNOSTIC ---")
    print(f"Final Bankroll:  ${final_bankroll:,.2f}")
    print(f"Total Return:    {total_return:.2f}%")
    print(f"Max Drawdown:    ${(df['Bankroll'].max() - df['Bankroll'].min()):,.2f}")
    print(f"Hand Volatility: {volatility:.2f} (High volatility is expected for Kelly)")
    
    # 3. Logic Check: Growth Rate
    # If Kelly is working, the slope of the bankroll should be less 'linear' than baseline
    print("\n--- LOGIC VERIFICATION ---")
    if volatility > 50: # Standard baseline volatility is usually < 20
        print("[PASS] High variance detected: Player is varying bet sizes.")
    else:
        print("[FAIL] Low variance detected: Player might still be flat-betting.")

    if final_bankroll > 9500: # 5,000 hands of flat betting usually drops to ~9600
        print("[INFO] Performance is beating or matching typical house edge decay.")

if __name__ == "__main__":
    analyze_kelly_logic()