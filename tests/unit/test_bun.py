import pytest
from bun import Bun
from tests.data import BUN_TEST_DATA

class TestBun:
    @pytest.mark.parametrize("name, price", BUN_TEST_DATA)
    def test_bun_name(self, name, price):
        """Тест проверки имени булки."""
        bun = Bun(name, price)
        
        # Проверка имени булки
        assert bun.get_name() == name

    @pytest.mark.parametrize("name, price", BUN_TEST_DATA)
    def test_bun_price(self, name, price):
        """Тест проверки цены булки."""
        bun = Bun(name, price)

        # Проверка цены булки
        assert bun.get_price() == price