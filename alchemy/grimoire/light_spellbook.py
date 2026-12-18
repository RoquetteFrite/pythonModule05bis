from . import light_validator


def light_spell_allowed_ingredients() -> list[str]:
    return ["earth", "air", "fire", "water"]


def light_spell_record(spell_name: str, ingredients: str) -> str:
    validated = light_validator.validate_ingredients(ingredients)
    if validated.endswith("- VALID"):
        return (f"Spell recorded: {spell_name} "
                f"({validated})")
    else:
        return f"Spell rejected: {spell_name} ({validated})"
