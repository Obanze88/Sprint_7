BASE_URL = 'https://qa-scooter.praktikum-services.ru'

CREATE_COURIER_URL = f'{BASE_URL}/api/v1/courier'
LOGIN_COURIER_URL = f'{BASE_URL}/api/v1/courier/login'

CREATE_ORDER_URL = f'{BASE_URL}/api/v1/orders'
ORDERS_LIST_URL = f'{BASE_URL}/api/v1/orders'
CANCEL_ORDER_URL = f'{BASE_URL}/api/v1/orders/cancel'


ORDER_DATA = {
    'firstName': 'Кирилл',
    'lastName': 'Головин',
    'address': 'Москва, улица Ленина, 10',
    'metroStation': 4,
    'phone': '+7 999 123 45 67',
    'rentTime': 3,
    'deliveryDate': '2026-12-20',
    'comment': 'Позвонить перед доставкой'
}