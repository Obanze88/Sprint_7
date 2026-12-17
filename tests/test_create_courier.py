import allure
import pytest

from api.courier_api import CourierApi
from helpers import generate_courier_data


class TestCreateCourier:

    @allure.title('Курьера можно создать')
    def test_create_courier_success(self, courier_data):
        response = CourierApi.create_courier(
            courier_data
        )

        assert response.status_code == 201
        assert response.json() == {
            'ok': True
        }

    @allure.title(
        'Нельзя создать двух одинаковых курьеров'
    )
    def test_create_duplicate_courier(
        self,
        courier_data
    ):
        first_response = CourierApi.create_courier(
            courier_data
        )

        second_response = CourierApi.create_courier(
            courier_data
        )

        assert first_response.status_code == 201
        assert second_response.status_code == 409
        assert second_response.json()['message'] == (
            'Этот логин уже используется. '
            'Попробуйте другой.'
        )

    @allure.title(
        'Нельзя создать курьера без обязательного поля'
    )
    @pytest.mark.parametrize(
        'missing_field',
        [
            'login',
            'password'
        ]
    )
    def test_create_courier_without_required_field(
        self,
        missing_field
    ):
        courier_data = generate_courier_data()

        courier_data.pop(
            missing_field
        )

        response = CourierApi.create_courier(
            courier_data
        )

        assert response.status_code == 400
        assert response.json()['message'] == (
            'Недостаточно данных для создания '
            'учетной записи'
        )

    @allure.title(
        'Нельзя создать курьера с существующим логином'
    )
    def test_create_courier_with_existing_login(
        self,
        courier_data
    ):
        first_response = CourierApi.create_courier(
            courier_data
        )

        second_courier_data = generate_courier_data()

        second_courier_data['login'] = (
            courier_data['login']
        )

        second_response = CourierApi.create_courier(
            second_courier_data
        )

        assert first_response.status_code == 201
        assert second_response.status_code == 409
        assert second_response.json()['message'] == (
            'Этот логин уже используется. '
            'Попробуйте другой.'
        )