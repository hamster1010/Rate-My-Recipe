import pandas as pd

def calculate_global_average(df, rating_col='avg_rating'):
    """
    Calculate the unweighted mean of recipe-level average
    ratings in the supplied DataFrame.
    """
    return df[rating_col].mean()

def compute_bayesian_score(df, C, m=10, rating_col='avg_rating', count_col='review_count'):
    """
    Compute a Bayesian weighted rating.

    Parameters:
        df: DataFrame containing recipe ratings and review counts.
        C: Reference mean rating.
        m: Prior weight controlling the strength of shrinkage.
        rating_col: Column containing average ratings.
        count_col: Column containing review counts.

    Returns:
        A Series containing adjusted recipe scores.
    """
    v = df[count_col]
    R = df[rating_col]
    
    # Bayesian shrinkage scoring calculation
    quality_score = (v / (v + m)) * R + (m / (v + m)) * C
    return quality_score


def aggregate_ratings(interactions: pd.DataFrame) -> pd.DataFrame:
    """
    Aggregate valid ratings by recipe ID.

    Parameters:
        interactions: DataFrame containing valid user ratings.

    Returns:
        DataFrame containing average ratings and review counts.
    """
    return interactions.groupby("recipe_id").agg(
        avg_rating=("rating", "mean"),
        review_count=("rating", "count")
    ).reset_index()


def merge_recipe_data(recipes: pd.DataFrame,
                      ratings: pd.DataFrame) -> pd.DataFrame:
    """
    Merge recipe metadata with rating statistics.

    Parameters:
        recipes: DataFrame containing recipe metadata.
        ratings: DataFrame containing aggregated ratings.

    Returns:
        Merged DataFrame containing recipes with valid ratings.
    """
    recipes = recipes.copy()
    ratings = ratings.copy()

    recipes["recipe_id"] = recipes["recipe_id"].astype(str)
    ratings["recipe_id"] = ratings["recipe_id"].astype(str)

    return pd.merge(recipes, ratings, on="recipe_id", how="inner")


def filter_by_prep_time(df: pd.DataFrame,
                        max_minutes: int = 30) -> pd.DataFrame:
    """
    Filter recipes by preparation time.

    Parameters:
        df: DataFrame containing recipe information.
        max_minutes: Maximum allowed preparation time.

    Returns:
        DataFrame containing recipes with preparation times
        between 1 and max_minutes.
    """
    return df[df["prep_time"].between(1, max_minutes)].copy()