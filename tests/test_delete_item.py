import allure


@allure.feature("Удаление объявления")
class TestDeleteItem:
    @allure.story("Позитивные сценарии")
    @allure.title("TC-22: Удаление существующего объявления")
    def test_delete_existing_item(self, api_client, test_item):
        with allure.step(f"Удалить объявление {test_item['id']}"):
            response = api_client.delete_item(test_item["id"])

        with allure.step("Проверить код ответа 200"):
            assert response.status_code == 200

        with allure.step("Проверить, что объявление удалено"):
            get_response = api_client.get_item_by_id(test_item["id"])
            assert get_response.status_code == 404

        print(f"\n+ Объявление {test_item['id']} удалено")

    @allure.story("Негативные сценарии")
    @allure.title("TC-23: Удаление несуществующего объявления")
    def test_delete_non_existent_item(self, api_client):
        non_existent_id = "99999999-9999-9999-9999-999999999999"

        with allure.step(f"Удалить несуществующее объявление {non_existent_id}"):
            response = api_client.delete_item(non_existent_id)

        with allure.step("Проверить код ответа 404"):
            assert response.status_code == 404

        print("\n+ Несуществующий id вернул 404")

    @allure.story("Корнер-кейсы")
    @allure.title("TC-24: Повторное удаление того же объявления")
    def test_delete_twice(self, api_client, test_item):
        with allure.step(f"Первое удаление объявления {test_item['id']}"):
            response1 = api_client.delete_item(test_item["id"])
            assert response1.status_code == 200

        with allure.step("Повторное удаление того же объявления"):
            response2 = api_client.delete_item(test_item["id"])
            assert response2.status_code == 404

        print("\n+ Повторное удаление вернуло 404")
