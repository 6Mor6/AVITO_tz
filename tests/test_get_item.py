import allure


@allure.feature("Получение объявления по ID")
class TestGetItem:
    @allure.story("Позитивные сценарии")
    @allure.title("TC-11: Получение существующего объявления")
    def test_get_existing_item(self, api_client, test_item):
        with allure.step(f"Получить объявление по id: {test_item['id']}"):
            get_response = api_client.get_item_by_id(test_item["id"])

        with allure.step("Проверить код ответа 200"):
            assert get_response.status_code == 200

        with allure.step("Проверить данные объявления"):
            items = get_response.json()
            assert len(items) == 1
            item = items[0]
            assert item["id"] == test_item["id"]
            assert item["sellerId"] == test_item["seller_id"]
            assert item["name"] == test_item["name"]
            assert item["price"] == test_item["price"]

        print(f"\n+ Получено объявление: {test_item['name']} за {test_item['price']} ₽")

    @allure.story("Негативные сценарии")
    @allure.title("TC-12: Получение с несуществующим id")
    def test_get_non_existent_item(self, api_client):
        non_existent_id = "99999999-9999-9999-9999-999999999999"

        with allure.step(f"Получить объявление с несуществующим id: {non_existent_id}"):
            response = api_client.get_item_by_id(non_existent_id)

        with allure.step("Проверить код ответа 404"):
            assert response.status_code == 404

        print("\n+ Несуществующий id вернул 404")

    @allure.story("Негативные сценарии")
    @allure.title("TC-13: Получение с id в формате строки")
    def test_get_item_invalid_id_format(self, api_client):
        with allure.step("Получить объявление с id='abc'"):
            response = api_client.get_item_by_id("abc")

        with allure.step("Проверить код ответа 400 или 404"):
            assert response.status_code in [400, 404]

        print("\n+ Некорректный формат id вернул ошибку")

    @allure.story("Негативные сценарии")
    @allure.title("TC-14: Получение с пустым id")
    def test_get_item_empty_id(self, api_client):
        with allure.step("Получить объявление с пустым id"):
            response = api_client.get_item_by_id("")

        with allure.step("Проверить код ответа 404"):
            assert response.status_code == 404

        print("\n+ Пустой id вернул 404")
