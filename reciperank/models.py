class Recipe:
    def __init__(self, recipe_id: str, name: str, prep_time: int):
        self.recipe_id = recipe_id
        self.name = name
        self.prep_time = prep_time
        
    def to_dict(self):
        return {
            "recipe_id": self.recipe_id,
            "name": self.name,
            "prep_time": self.prep_time
        }
        