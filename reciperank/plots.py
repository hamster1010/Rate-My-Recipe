import matplotlib.pyplot as plt
import numpy as np

def plot_bayesian_comparison(df, top_n=10):
    """
    Plot a horizontal bar chart showing the top N recipes 
    ranked by the Bayesian quality score.
    """
    plt.figure(figsize=(10, 6))
    top_df = df.head(top_n).sort_values(by='quality_score', ascending=True)
    
    plt.barh(top_df['name'], top_df['quality_score'], color='mediumseagreen')
    plt.xlabel('Bayesian Quality Score', fontsize=12)
    plt.ylabel('Recipe Name', fontsize=12)
    plt.title(f'Top {top_n} Recipes Ranked by Bayesian Production Pipeline', fontsize=14)
    plt.grid(axis='x', linestyle='--', alpha=0.7)
    plt.tight_layout()
    plt.show()
