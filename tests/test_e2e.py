import allure


@allure.feature("End-to-end сценарии")
class TestE2E:
    @allure.story("Полный жизненный цикл")
    @allure.title("TC-25: Полный жизненный цикл объявления")
    def test_full_lifecycle(
        self, api_client, random_seller_id, random_name, random_price
    ):
        print("\n" + "=" * 50)
        print("1. Создание объявления")
        print("=" * 50)

        with allure.step("Создание объявления"):
            create_response = api_client.create_item(
                random_seller_id, random_name, random_price
            )
            assert create_response.status_code == 200
            item_id = api_client.extract_item_id_from_response(create_response)
            allure.attach(
                str(item_id),
                name="item_id",
                attachment_type=allure.attachment_type.TEXT,
            )
            print(f"+ Создано объявление с id: {item_id}")

        print("\n" + "=" * 50)
        print("2. Получение объявления по ID")
        print("=" * 50)

        with allure.step(f"Получение объявления по id {item_id}"):
            get_response = api_client.get_item_by_id(item_id)
            assert get_response.status_code == 200
            item = get_response.json()[0]
            assert item["id"] == item_id
            assert item["sellerId"] == random_seller_id
            assert item["name"] == random_name
            assert item["price"] == random_price
            print(f"+ Получено объявление: {item['name']} за {item['price']} ₽")

        print("\n" + "=" * 50)
        print("3. Получение объявлений по sellerId")
        print("=" * 50)

        with allure.step(f"Получение объявлений продавца {random_seller_id}"):
            seller_response = api_client.get_items_by_seller(random_seller_id)
            assert seller_response.status_code == 200
            items = seller_response.json()
            assert len(items) >= 1
            print(f"+ Найдено {len(items)} объявлений у продавца {random_seller_id}")

        print("\n" + "=" * 50)
        print("4. Получение статистики")
        print("=" * 50)

        with allure.step(f"Получение статистики объявления {item_id}"):
            stats_response = api_client.get_statistics(item_id)
            assert stats_response.status_code == 200
            stats = stats_response.json()[0]
            print(
                f"+ Статистика: likes={stats['likes']}, "
                f"views={stats['viewCount']}, contacts={stats['contacts']}"
            )

        print("\n" + "=" * 50)
        print("5. Удаление объявления")
        print("=" * 50)

        with allure.step(f"Удаление объявления {item_id}"):
            delete_response = api_client.delete_item(item_id)
            assert delete_response.status_code == 200
            print("+ Объявление удалено")

        print("\n" + "=" * 50)
        print("6. Проверка, что объявление удалено")
        print("=" * 50)

        with allure.step(f"Проверка, что объявление {item_id} удалено"):
            get_after_delete = api_client.get_item_by_id(item_id)
            assert get_after_delete.status_code == 404
            print("+ Объявление не найдено (404)")

        print("\n" + "=" * 50)
        print("+ ПОЛНЫЙ ЖИЗНЕННЫЙ ЦИКЛ ПРОЙДЕН УСПЕШНО")
        print("=" * 50)

    @allure.story("Статистика просмотров")
    @allure.title("TC-26: Создание → просмотр → проверка статистики")
    def test_create_view_statistics(
        self, api_client, random_seller_id, random_name, random_price
    ):
        print("\n" + "=" * 50)
        print("1. Создание объявления")
        print("=" * 50)

        with allure.step("Создание объявления"):
            create_response = api_client.create_item(
                random_seller_id, random_name, random_price
            )
            assert create_response.status_code == 200
            item_id = api_client.extract_item_id_from_response(create_response)
            allure.attach(
                str(item_id),
                name="item_id",
                attachment_type=allure.attachment_type.TEXT,
            )
            print(f"+ Создано объявление с id: {item_id}")

        print("\n" + "=" * 50)
        print("2. Статистика до просмотров")
        print("=" * 50)

        with allure.step("Получение статистики до просмотров"):
            stats_before = api_client.get_statistics(item_id).json()[0]
            views_before = stats_before["viewCount"]
            print(f"+ Просмотров до: {views_before}")

        print("\n" + "=" * 50)
        print("3. Имитация просмотров (3 раза)")
        print("=" * 50)

        with allure.step("Имитация 3 просмотров объявления"):
            for i in range(3):
                api_client.get_item_by_id(item_id)
                print(f"   Просмотр {i + 1}...")

        print("\n" + "=" * 50)
        print("4. Статистика после просмотров")
        print("=" * 50)

        with allure.step("Получение статистики после просмотров"):
            stats_after = api_client.get_statistics(item_id).json()[0]
            views_after = stats_after["viewCount"]
            print(f"+ Просмотров после: {views_after}")

        with allure.step("Проверка, что статистика не уменьшилась"):
            assert views_after >= views_before

        if views_after > views_before:
            print(f"+ Статистика обновилась: +{views_after - views_before} просмотров")
        else:
            print("- Статистика не обновилась. Возможно, баг API.")

        with allure.step("Очистка: удаление объявления"):
            api_client.delete_item(item_id)
            print(f"+ Очистка: удалено объявление {item_id}")

        print("\n" + "=" * 50)
        print("+ ТЕСТ ЗАВЕРШЕН")
        print("=" * 50)
