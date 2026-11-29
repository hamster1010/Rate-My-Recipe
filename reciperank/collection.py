import pandas as pd
from reciperank.models import Recipe

def load_recipes_from_csv(file_path: str) -> list[Recipe]:
    """Load raw recipe data and parse native columns."""
    df = pd.read_csv(file_path)
    # Remove recipes with missing essential fields
    df = df.dropna(subset=["id", "name", "minutes"])
    recipes = []
    
    for _, row in df.iterrows():
        recipe = Recipe(
            recipe_id=str(row["id"]),
            name=str(row["name"]),
            prep_time=int(row["minutes"])
        )
        recipes.append(recipe)
        
    return recipes

def recipes_to_dataframe(recipes: list[Recipe]) -> pd.DataFrame:
    """Convert Recipe objects to a pandas DataFrame."""
    data = [recipe.to_dict() for recipe in recipes]
    return pd.DataFrame(data)


def clean_interactions(df: pd.DataFrame) -> pd.DataFrame:
    """Keep valid ratings from 1 to 5."""
    valid = df.dropna(subset=["recipe_id", "rating"])
    return valid[valid["rating"].between(1, 5)].copy()