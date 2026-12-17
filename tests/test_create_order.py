import allure
import pytest

from api.order_api import OrderApi
from data import ORDER_DATA


class TestCreateOrder:

    @allure.title(
        'Создание заказа с разными вариантами цвета'
    )
    @pytest.mark.parametrize(
        'color_data',
        [
            {'color': ['BLACK']},
            {'color': ['GREY']},
            {'color': ['BLACK', 'GREY']},
            {}
        ]
    )
    def test_create_order_with_different_colors(
        self,
        color_data,
        created_orders
    ):
        order_data = ORDER_DATA.copy()
        order_data.update(color_data)

        response = OrderApi.create_order(
            order_data
        )

        assert response.status_code == 201
        assert 'track' in response.json()
        assert isinstance(
            response.json()['track'],
            int
        )

        created_orders.append(
            response.json()['track']
        )