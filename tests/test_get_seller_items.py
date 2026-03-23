import allure


@allure.feature("Получение объявлений по sellerId")
class TestGetSellerItems:
    @allure.story("Позитивные сценарии")
    @allure.title("TC-15: Получение объявлений продавца с объявлениями")
    def test_get_seller_items_with_ads(self, api_client, random_seller_id):
        names = ["Cat1", "Cat2"]
        prices = [1000, 2000]
        item_ids = []

        with allure.step("Создать 2 объявления для продавца"):
            for name, price in zip(names, prices):
                response = api_client.create_item(random_seller_id, name, price)
                assert response.status_code == 200
                item_id = api_client.extract_item_id_from_response(response)
                item_ids.append(item_id)
                print(f"+ Создано объявление: {name} за {price} ₽")

        with allure.step(f"Получить объявления продавца {random_seller_id}"):
            response = api_client.get_items_by_seller(random_seller_id)

        with allure.step("Проверить код ответа 200"):
            assert response.status_code == 200

        with allure.step("Проверить количество и данные объявлений"):
            items = response.json()
            assert len(items) == 2
            for item in items:
                assert item["sellerId"] == random_seller_id

        print(f"\n+ Найдено {len(items)} объявлений у продавца {random_seller_id}")

        with allure.step("Очистка: удалить созданные объявления"):
            for item_id in item_ids:
                api_client.delete_item(item_id)
                print(f"+ Очистка: удалено объявление {item_id}")

    @allure.story("Позитивные сценарии")
    @allure.title("TC-16: Получение объявлений продавца без объявлений")
    def test_get_seller_items_no_ads(self, api_client, random_seller_id):
        with allure.step(
            f"Очистка существующих объявлений продавца {random_seller_id}"
        ):
            existing_items = api_client.get_items_by_seller(random_seller_id).json()
            for item in existing_items:
                api_client.delete_item(item["id"])
                print(f"+ Очистка: удалено существующее объявление {item['id']}")

        with allure.step(
            f"Получить объявления продавца {random_seller_id} без объявлений"
        ):
            response = api_client.get_items_by_seller(random_seller_id)

        with allure.step("Проверить код ответа 200"):
            assert response.status_code == 200

        with allure.step("Проверить, что вернулся пустой массив"):
            items = response.json()
            assert items == []

        print(f"\n+ У продавца {random_seller_id} нет объявлений")

    @allure.story("Негативные сценарии")
    @allure.title("TC-17: Получение с sellerId вне диапазона")
    def test_get_seller_items_invalid_seller_id(self, api_client):
        with allure.step("Получить объявления с sellerId=111110"):
            url = f"{api_client.base_url}/api/1/111110/item"
            response = api_client.session.get(url)

        with allure.step("Проверить код ответа 200 (баг BUG-007)"):
            assert response.status_code == 200

        print("\n- БАГ BUG-007: sellerId=111110 вернул 200, ожидался 400")

    @allure.story("Негативные сценарии")
    @allure.title("TC-18: Получение с sellerId в формате строки")
    def test_get_seller_items_string_id(self, api_client):
        with allure.step("Получить объявления с sellerId='abc'"):
            url = f"{api_client.base_url}/api/1/abc/item"
            response = api_client.session.get(url)

        with allure.step("Проверить код ответа 400"):
            assert response.status_code == 400

        print("\n+ sellerId в формате строки вернул 400")
