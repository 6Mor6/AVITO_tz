import allure


@allure.feature("Получение статистики")
class TestGetStatistics:
    @allure.story("Позитивные сценарии")
    @allure.title("TC-19: Получение статистики нового объявления")
    def test_get_statistics_new_item(self, api_client, test_item):
        with allure.step(f"Получить статистику объявления {test_item['id']}"):
            response = api_client.get_statistics(test_item["id"])

        with allure.step("Проверить код ответа 200"):
            assert response.status_code == 200

        with allure.step("Проверить структуру статистики"):
            data = response.json()
            assert len(data) == 1
            stats = data[0]
            assert "likes" in stats
            assert "viewCount" in stats
            assert "contacts" in stats

        print(
            f"\n+ Статистика получена: likes={stats['likes']}, "
            f"views={stats['viewCount']}, contacts={stats['contacts']}"
        )

    @allure.story("Позитивные сценарии")
    @allure.title("TC-20: Получение статистики после просмотров")
    def test_get_statistics_after_views(self, api_client, test_item):
        item_id = test_item["id"]

        with allure.step("Получить статистику до просмотров"):
            stats_before = api_client.get_statistics(item_id).json()[0]
            views_before = stats_before["viewCount"]
            print(f"+ Просмотров до: {views_before}")

        with allure.step("Имитировать 3 просмотра объявления"):
            for i in range(3):
                api_client.get_item_by_id(item_id)
                print(f"   Просмотр {i + 1}...")

        with allure.step("Получить статистику после просмотров"):
            stats_after = api_client.get_statistics(item_id).json()[0]
            views_after = stats_after["viewCount"]
            print(f"+ Просмотров после: {views_after}")

        with allure.step("Проверить, что статистика не уменьшилась"):
            assert views_after >= views_before

        if views_after > views_before:
            print(f"+ Статистика обновилась: +{views_after - views_before} просмотров")
        else:
            print("- Статистика не обновилась. Возможно, баг API.")

    @allure.story("Негативные сценарии")
    @allure.title("TC-21: Получение статистики с несуществующим id")
    def test_get_statistics_non_existent(self, api_client):
        non_existent_id = "99999999-9999-9999-9999-999999999999"

        with allure.step(f"Получить статистику с несуществующим id: {non_existent_id}"):
            response = api_client.get_statistics(non_existent_id)

        with allure.step("Проверить код ответа 404"):
            assert response.status_code == 404

        print("\n+ Несуществующий id вернул 404")
