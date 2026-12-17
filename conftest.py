import pytest

from api.courier_api import CourierApi
from api.order_api import OrderApi
from helpers import generate_courier_data


@pytest.fixture
def courier_data():
    data = generate_courier_data()

    yield data

    login_data = {
        'login': data['login'],
        'password': data['password']
    }

    response = CourierApi.login_courier(login_data)

    if response.status_code == 200:
        courier_id = response.json()['id']
        CourierApi.delete_courier(courier_id)


@pytest.fixture
def created_courier():
    data = generate_courier_data()

    CourierApi.create_courier(data)

    yield data

    login_data = {
        'login': data['login'],
        'password': data['password']
    }

    response = CourierApi.login_courier(login_data)

    if response.status_code == 200:
        courier_id = response.json()['id']
        CourierApi.delete_courier(courier_id)


@pytest.fixture
def created_orders():
    tracks = []

    yield tracks

    for track in tracks:
        OrderApi.cancel_order(track)