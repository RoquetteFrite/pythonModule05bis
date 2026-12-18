from . import light_spellbook


def validate_ingredients(ingredients: str) -> str:
    allowed = light_spellbook.light_spell_allowed_ingredients()
    for ingredient in ingredients.split(" "):
        if ingredient.lower().strip(",.") in [x.lower() for x in allowed]:
            return ingredients + " - VALID"
    return ingredients + " - INVALID"
