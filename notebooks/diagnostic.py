import pandas as pd

# Load the data
df = pd.read_csv('data/baseline_results.csv')

# Calculate the change in bankroll between each hand
df['Result'] = df['Bankroll'].diff()

# Categorize results
wins = df[df['Result'] > 0]
losses = df[df['Result'] < 0]
pushes = df[df['Result'] == 0]

print("--- DIAGNOSTIC REPORT ---")
print(f"Total Hands Analyzed: {len(df)}")
print(f"Wins: {len(wins)} ({len(wins)/len(df)*100:.1f}%)")
print(f"Losses: {len(losses)} ({len(losses)/len(df)*100:.1f}%)")
print(f"Pushes: {len(pushes)} ({len(pushes)/len(df)*100:.1f}%)")