import pytest
from bun import Bun
from tests.data import BUN_TEST_DATA

class TestBun:
    @pytest.mark.parametrize("name, price", BUN_TEST_DATA)
    def test_bun_creation(self, name, price):
        bun = Bun(name, price)

        # Проверка имени булки
        assert bun.get_name() == name

        # Проверка цены булки
        assert bun.get_price() == price