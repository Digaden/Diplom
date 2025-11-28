import pytest
from burger import Burger
from bun import Bun
from ingredient import Ingredient
from tests.data import BURGER_TEST_DATA

class TestBurger:
    @pytest.mark.parametrize("bun_name, bun_price, ingredients", BURGER_TEST_DATA)
    def test_price_and_receipt(self, bun_name, bun_price, ingredients):
        bun = Bun(bun_name, bun_price)
        burger = Burger()
        burger.set_buns(bun)
        for name, price in ingredients:
            burger.add_ingredient(Ingredient(name, price))
        
        expected_price = bun.get_price() * 2 + sum(price for _, price in ingredients)
        assert burger.get_price() == expected_price

    def test_receipt_format(self):
        bun = Bun("black bun", 100.0)
        burger = Burger()
        ing1 = Ingredient("hot sauce", 100.0)
        ing2 = Ingredient("cutlet", 150.0)
        burger.set_buns(bun)
        burger.add_ingredient(ing1)
        burger.add_ingredient(ing2)
        receipt = burger.get_receipt()
        expected_lines = [
            f"(==== {bun.get_name()} ====)",
            f"= sauce {ing1.get_name()} =",
            f"= filling {ing2.get_name()} =",
            f"(==== {bun.get_name()} ====)\n",
            f"Price: {burger.get_price()}",
        ]
        expected = "\n".join(expected_lines)
        assert receipt == expected

    def test_move_and_remove_ingredient(self):
        bun = Bun("sesame", 120.0)
        burger = Burger()
        ing1 = Ingredient("sauce", 10.0)
        ing2 = Ingredient("patty", 20.0)
        ing3 = Ingredient("lettuce", 5.0)

        burger.set_buns(bun)
        burger.add_ingredient(ing1)
        burger.add_ingredient(ing2)
        burger.add_ingredient(ing3)

        burger.move_ingredient(1, 2)
        assert ing2.get_name() == burger.ingredients[2].get_name()

        burger.remove_ingredient(0)
        receipt = burger.get_receipt()
        assert ing2.get_name() in receipt
        assert ing1.get_name() not in receipt
        assert ing3.get_name() in receipt

    @pytest.mark.parametrize("bun_price, ing_prices, expected", [
        (100.0, [50.0, 60.0], 100.0*2 + 50 + 60),
        (150.0, [], 150.0*2),
        (200.0, [100.0], 200.0*2 + 100.0),
    ])
    def test_price_with_params(self, bun_price, ing_prices, expected):
        bun = Bun("test bun", bun_price)
        burger = Burger()
        burger.set_buns(bun)
        for p in ing_prices:
            burger.add_ingredient(Ingredient("filling", p))
        assert burger.get_price() == expected