import pandas as pd
from reciperank.models import Recipe

def load_recipes_from_csv(file_path: str) -> list[Recipe]:
    """Load raw recipe data and parse native columns."""
    df = pd.read_csv(file_path)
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
