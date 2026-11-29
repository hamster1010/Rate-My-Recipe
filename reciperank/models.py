class Recipe:
    """Represent a recipe with its ID, name and preparation time."""

    def __init__(self, recipe_id: str, name: str, prep_time: int):
        """
        Initialize a Recipe object.

        Parameters:
            recipe_id: Unique identifier of the recipe.
            name: Name of the recipe.
            prep_time: Preparation time in minutes.
        """
        self.recipe_id = recipe_id
        self.name = name
        self.prep_time = prep_time

    def to_dict(self) -> dict:
        """Return the recipe attributes as a dictionary."""
        return {
            "recipe_id": self.recipe_id,
            "name": self.name,
            "prep_time": self.prep_time
        }