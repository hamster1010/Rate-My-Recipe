import numpy as np

# 1. Scoring constants: valid score range (from 1 to 10)
MIN_SCORE = 1
MAX_SCORE = 10

# 2. Evaluation categories: four core dimensions for evaluating quick recipes
CATEGORIES = ["taste", "health", "convenience", "appearance"]

# 3. Weight configuration: weight ratio for each dimension (must sum up to 1.0)
# (Given our focus on quick recipes, "convenience" and "taste" get higher weights!)
WEIGHTS = {
    "taste": 0.35,
    "health": 0.25,
    "convenience": 0.30,
    "appearance": 0.10
}

def validate_scores(scores: dict) -> None:
    """Validate that all category scores are present and within the valid range."""
    for category in CATEGORIES:
        if category not in scores:
            raise ValueError(f"Missing score for category: {category}")
        score = scores[category]
        if not (MIN_SCORE <= score <= MAX_SCORE):
            raise ValueError(f"Score for category '{category}' must be between {MIN_SCORE} and {MAX_SCORE}")

def calculate_overall_score(scores: dict) -> float:
    """Calculate the weighted overall score based on the defined weights."""
    validate_scores(scores)
    values = [scores[cat] for cat in CATEGORIES]
    weights_list = [WEIGHTS[cat] for cat in CATEGORIES]
    return round(float(np.average(values, weights=weights_list)), 2)
