import allure
import pytest
from utils.api_client import ApiClient
from utils.generators import generate_seller_id, generate_name, generate_price


@pytest.fixture
def api_client():
    return ApiClient()


@pytest.fixture
def random_seller_id():
    return generate_seller_id()


@pytest.fixture
def random_name():
    return generate_name()


@pytest.fixture
def random_price():
    return generate_price()


@pytest.fixture
def test_item(api_client, random_seller_id, random_name, random_price):
    """Создает объявление и автоматически удаляет его после теста"""
    with allure.step("Создание объявления для теста"):
        create_response = api_client.create_item(
            random_seller_id, random_name, random_price
        )
        assert create_response.status_code == 200
        item_id = api_client.extract_item_id_from_response(create_response)
        allure.attach(
            str(item_id), name="item_id", attachment_type=allure.attachment_type.TEXT
        )

    item_data = {
        "id": item_id,
        "seller_id": random_seller_id,
        "name": random_name,
        "price": random_price,
    }

    yield item_data

    with allure.step(f"Очистка: удаление объявления {item_id}"):
        api_client.delete_item(item_id)
        print(f"\n+ Очистка: объявление {item_id} удалено")
