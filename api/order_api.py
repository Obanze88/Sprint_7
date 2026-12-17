import allure
import requests

from data import (
    CREATE_ORDER_URL,
    ORDERS_LIST_URL,
    CANCEL_ORDER_URL
)


class OrderApi:

    @staticmethod
    @allure.step('Создать заказ')
    def create_order(order_data):
        return requests.post(
            CREATE_ORDER_URL,
            json=order_data
        )

    @staticmethod
    @allure.step('Получить список заказов')
    def get_orders():
        return requests.get(
            ORDERS_LIST_URL
        )

    @staticmethod
    @allure.step('Отменить заказ')
    def cancel_order(track):
        return requests.put(
            CANCEL_ORDER_URL,
            params={
                'track': track
            }
        )