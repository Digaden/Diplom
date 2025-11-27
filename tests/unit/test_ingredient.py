import pytest
from ingredient import Ingredient
from tests.data import INGREDIENTS_TEST_DATA

class TestIngredient:
    def test_creation_with_sauce(self):
        type_, name, price = INGREDIENTS_TEST_DATA["sauce"]
        ing = Ingredient(type_, name, price)
        assert ing.get_name() == name
        assert ing.get_type() == type_
        assert ing.get_price() == price

    def test_creation_with_filling(self):
        type_, name, price = INGREDIENTS_TEST_DATA["filling"]
        ing = Ingredient(type_, name, price)
        assert ing.get_name() == name
        assert ing.get_type() == type_
        assert ing.get_price() == price

    def test_type_constant_sauce(self):
        assert INGREDIENT_TYPE_SAUCE == "SAUCE"

    def test_type_constant_filling(self):
        assert INGREDIENT_TYPE_FILLING == "FILLING"