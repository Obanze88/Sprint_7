import allure
import pytest

from api.courier_api import CourierApi
from helpers import generate_random_string


class TestLoginCourier:

    @allure.title(
        'Курьер может авторизоваться'
    )
    def test_login_courier_success(
        self,
        created_courier
    ):
        login_data = {
            'login': created_courier['login'],
            'password': created_courier['password']
        }

        response = CourierApi.login_courier(
            login_data
        )

        assert response.status_code == 200
        assert 'id' in response.json()
        assert isinstance(
            response.json()['id'],
            int
        )

    @allure.title(
        'Для авторизации нужны обязательные поля'
    )
    @pytest.mark.parametrize(
        'missing_field',
        [
            'login',
            'password'
        ]
    )
    def test_login_without_required_field(
        self,
        created_courier,
        missing_field
    ):
        login_data = {
            'login': created_courier['login'],
            'password': created_courier['password']
        }

        login_data.pop(
            missing_field
        )

        response = CourierApi.login_courier(
            login_data
        )

        assert response.status_code == 400
        assert response.json()['message'] == (
            'Недостаточно данных для входа'
        )

    @allure.title(
        'Нельзя авторизоваться с неправильными данными'
    )
    @pytest.mark.parametrize(
        'incorrect_field',
        [
            'login',
            'password'
        ]
    )
    def test_login_with_incorrect_credentials(
        self,
        created_courier,
        incorrect_field
    ):
        login_data = {
            'login': created_courier['login'],
            'password': created_courier['password']
        }

        login_data[incorrect_field] = (
            generate_random_string(15)
        )

        response = CourierApi.login_courier(
            login_data
        )

        assert response.status_code == 404
        assert response.json()['message'] == (
            'Учетная запись не найдена'
        )

    @allure.title(
        'Нельзя авторизоваться несуществующим пользователем'
    )
    def test_login_nonexistent_courier(self):
        login_data = {
            'login': generate_random_string(15),
            'password': generate_random_string(15)
        }

        response = CourierApi.login_courier(
            login_data
        )

        assert response.status_code == 404
        assert response.json()['message'] == (
            'Учетная запись не найдена'
        )