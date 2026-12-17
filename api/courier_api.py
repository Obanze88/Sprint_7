import allure
import requests

from data import (
    CREATE_COURIER_URL,
    LOGIN_COURIER_URL
)


class CourierApi:

    @staticmethod
    @allure.step('Создать курьера')
    def create_courier(courier_data):
        return requests.post(
            CREATE_COURIER_URL,
            json=courier_data
        )

    @staticmethod
    @allure.step('Авторизовать курьера')
    def login_courier(login_data):
        return requests.post(
            LOGIN_COURIER_URL,
            json=login_data
        )

    @staticmethod
    @allure.step('Удалить курьера')
    def delete_courier(courier_id):
        return requests.delete(
            f'{CREATE_COURIER_URL}/{courier_id}'
        )