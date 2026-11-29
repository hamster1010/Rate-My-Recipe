import pandas as pd
from reciperank.models import Recipe

def load_recipes_from_csv(file_path: str) -> list[Recipe]:
    """
    Load recipe data and remove missing essential fields.

    Parameters:
        file_path: Path to the recipe CSV file.

    Returns:
        A list of Recipe objects.
    """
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
    """
    Convert Recipe objects into a pandas DataFrame.

    Parameters:
        recipes: List of Recipe objects.

    Returns:
        DataFrame containing recipe IDs, names and preparation times.
    """
    data = [recipe.to_dict() for recipe in recipes]
    return pd.DataFrame(data)


def clean_interactions(df: pd.DataFrame) -> pd.DataFrame:
    """
    Retain valid ratings between 1 and 5.

    Parameters:
        df: DataFrame containing user interactions.

    Returns:
        Cleaned DataFrame containing valid rating records.
    """
    valid = df.dropna(subset=["recipe_id", "rating"])
    return valid[valid["rating"].between(1, 5)].copy()