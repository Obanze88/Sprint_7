import allure
import pytest

from api.order_api import OrderApi
from data import ORDER_DATA


class TestCreateOrder:

    @allure.title(
        'Создание заказа с разными вариантами цвета'
    )
    @pytest.mark.parametrize(
        'color',
        [
            ['BLACK'],
            ['GREY'],
            ['BLACK', 'GREY'],
            None
        ]
    )
    def test_create_order_with_different_colors(
        self,
        color
    ):
        order_data = ORDER_DATA.copy()

        if color is not None:
            order_data['color'] = color

        response = OrderApi.create_order(
            order_data
        )

        try:
            assert response.status_code == 201
            assert 'track' in response.json()
            assert isinstance(
                response.json()['track'],
                int
            )

        finally:
            if response.status_code == 201:
                track = response.json()['track']

                OrderApi.cancel_order(
                    track
                )