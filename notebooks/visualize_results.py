import pandas as pd
import matplotlib.pyplot as plt
import os

def plot_trio():
    # 1. Load the data
    try:
        df_base = pd.read_csv('data/baseline_results.csv')
        df_full = pd.read_csv('data/kelly_results.csv')
        df_quart = pd.read_csv('data/quarter_kelly_results.csv')
    except FileNotFoundError:
        print("Error: One or more CSV files are missing. Run main.py first.")
        return

    # 2. Setup Figure
    plt.style.use('seaborn-v0_8-muted') # Cleaner academic style
    fig, ax = plt.subplots(figsize=(14, 8))
    
    # 3. Plotting with specific Z-orders to ensure visibility
    ax.plot(df_base['Hand'], df_base['Bankroll'], label='Baseline (Flat $10)', 
            color='gray', linestyle='--', alpha=0.8, zorder=1)
    
    ax.plot(df_full['Hand'], df_full['Bankroll'], label='Full Kelly (High Risk)', 
            color='#d62728', alpha=0.5, linewidth=1, zorder=2)
    
    ax.plot(df_quart['Hand'], df_quart['Bankroll'], label='Quarter Kelly (Optimized)', 
            color='#2ca02c', linewidth=2.5, zorder=3)

    # 4. Highlight Starting Capital
    ax.axhline(y=10000, color='black', linewidth=1.2, label='Starting Capital ($10,000)', zorder=0)
    
    # 5. Create a Summary Stats Text Box
    stats_text = (
        f"Final Results:\n"
        f"-------------------\n"
        f"Quarter Kelly: ${df_quart['Bankroll'].iloc[-1]:,.2f}\n"
        f"Baseline:      ${df_base['Bankroll'].iloc[-1]:,.2f}\n"
        f"Full Kelly:    ${df_full['Bankroll'].iloc[-1]:,.2f}"
    )
    
    # Position the box in the lower-left or upper-left depending on your lines
    props = dict(boxstyle='round', facecolor='white', alpha=0.8, edgecolor='silver')
    ax.text(0.02, 0.05, stats_text, transform=ax.transAxes, fontsize=11,
            verticalalignment='bottom', bbox=props, family='monospace')

    # 6. Labels and Aesthetics
    ax.set_title('Monte Carlo Simulation: Comparison of Betting Strategies', fontsize=16, fontweight='bold', pad=20)
    ax.set_xlabel('Number of Hands Played', fontsize=13)
    ax.set_ylabel('Bankroll Value ($)', fontsize=13)
    
    ax.legend(loc='upper left', frameon=True)
    ax.grid(True, which='major', linestyle=':', alpha=0.6)
    
    # Ensure reports directory exists
    if not os.path.exists('reports'):
        os.makedirs('reports')
        
    # 7. Save and Show
    plt.tight_layout()
    plt.savefig('reports/trio_comparison.png', dpi=300)
    print("Graph saved to reports/trio_comparison.png")
    plt.show()

if __name__ == "__main__":
    plot_trio()