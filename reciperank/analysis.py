import pandas as pd
import numpy as np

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
