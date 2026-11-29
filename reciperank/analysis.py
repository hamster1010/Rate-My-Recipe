import pandas as pd
import numpy as np

def calculate_global_average(df, rating_col='avg_rating'):
    """
    Calculate the global average rating (C) for the entire dataset.
    """
    return df[rating_col].mean()

def compute_bayesian_score(df, C, m=10, rating_col='avg_rating', count_col='review_count'):
    """
    Compute the Bayesian shrinkage quality score to eliminate low-review bias.
    Formula: Weighted average between item's average rating and global average.
    """
    v = df[count_col]
    R = df[rating_col]
    
    # Bayesian shrinkage scoring calculation
    quality_score = (v / (v + m)) * R + (m / (v + m)) * C
    return quality_score
