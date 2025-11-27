from ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING

# Тестовые данные для булок
BUN_TEST_DATA = [
    ("black bun", 100.0),
    ("white bun", 200.0),
    ("sesame bun", 250.0)
]

# Тестовые данные для компонентов бургера
BURGER_TEST_DATA = [
    ("white bun", 200.0, [("hot sauce", 100.0), ("cutlet", 150.0)]),
    ("black bun", 100.0, [("hot sauce", 100.0), ("cutlet", 150.0)]),
    ("sesame", 120.0, [("sauce", 10.0), ("patty", 20.0), ("lettuce", 5.0)]),
]

# Константы для ингредиентов
INGREDIENTS_TEST_DATA = {
    "sauce": (INGREDIENT_TYPE_SAUCE, "hot sauce", 100.0),
    "filling": (INGREDIENT_TYPE_FILLING, "cutlet", 150.0),
}