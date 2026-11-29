import matplotlib.pyplot as plt

def plot_bayesian_comparison(df, top_n=10):
    """
    Plot the top recipes ranked by Bayesian quality scores.

    Parameters:
        df: DataFrame containing ranked recipes.
        top_n: Number of recipes to display.

    Returns:
        None.
    """
    plt.figure(figsize=(10, 6))
    top_df = df.head(top_n).sort_values(by='quality_score', ascending=True)
    
    plt.barh(top_df['name'], top_df['quality_score'], color='mediumseagreen')
    plt.xlabel('Bayesian Quality Score', fontsize=12)
    plt.ylabel('Recipe Name', fontsize=12)
    plt.title(f'Top {top_n} Recipes by Bayesian Score', fontsize=14)
    plt.grid(axis='x', linestyle='--', alpha=0.7)
    plt.tight_layout()
    plt.show()


def plot_review_count_comparison(df, top_n=10):
    """
    Compare review counts under two ranking methods.

    Parameters:
        df: DataFrame containing ratings and Bayesian scores.
        top_n: Number of top recipes selected for each method.

    Returns:
        None.
    """
    naive_top = df.nlargest(top_n, "avg_rating")
    bayesian_top = df.nlargest(top_n, "quality_score")

    labels = ["Naive ranking", "Bayesian ranking"]
    counts = [
        naive_top["review_count"].mean(),
        bayesian_top["review_count"].mean()
    ]

    plt.figure(figsize=(7, 5))
    plt.bar(labels, counts, color=["steelblue", "mediumseagreen"])
    plt.ylabel("Average number of ratings")
    plt.title(f"Review Count Comparison of Top {top_n} Recipes")
    plt.tight_layout()
    plt.show()