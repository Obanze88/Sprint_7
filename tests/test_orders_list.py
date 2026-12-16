import allure

from api.order_api import OrderApi


class TestOrdersList:

    @allure.title(
        'В ответе ручки списка заказов возвращается список'
    )
    def test_orders_list_response_contains_orders(self):
        response = OrderApi.get_orders()

        assert response.status_code == 200
        assert 'orders' in response.json()
        assert isinstance(
            response.json()['orders'],
            list
        )