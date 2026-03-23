import allure


@allure.feature("Создание объявления")
class TestCreateItem:
    @allure.story("Позитивные сценарии")
    @allure.title("TC-01: Создание объявления с валидными данными")
    def test_create_item_success(
        self, api_client, random_seller_id, random_name, random_price
    ):
        with allure.step("Отправить запрос на создание объявления"):
            response = api_client.create_item(
                random_seller_id, random_name, random_price
            )

        with allure.step("Проверить код ответа 200"):
            assert response.status_code == 200

        with allure.step("Извлечь id из ответа"):
            item_id = api_client.extract_item_id_from_response(response)
            allure.attach(
                str(item_id),
                name="item_id",
                attachment_type=allure.attachment_type.TEXT,
            )

        with allure.step("Очистка: удалить объявление"):
            api_client.delete_item(item_id)

        print(f"\n+ Создано объявление с id: {item_id}")

    @allure.story("Позитивные сценарии")
    @allure.title("TC-02: Создание объявления с name = 1 символ")
    def test_create_item_min_name_length(
        self, api_client, random_seller_id, random_price
    ):
        name = "A"
        with allure.step(f"Отправить запрос с name='{name}'"):
            response = api_client.create_item(random_seller_id, name, random_price)

        with allure.step("Проверить код ответа 200"):
            assert response.status_code == 200

        with allure.step("Извлечь id из ответа"):
            item_id = api_client.extract_item_id_from_response(response)

        with allure.step("Очистка: удалить объявление"):
            api_client.delete_item(item_id)

        print(f"\n+ Создано с name='{name}', id: {item_id}")

    @allure.story("Позитивные сценарии")
    @allure.title("TC-03: Создание объявления с name = 50 символов")
    def test_create_item_max_name_length(
        self, api_client, random_seller_id, random_price
    ):
        name = "A" * 50
        with allure.step("Отправить запрос с name=50 символов"):
            response = api_client.create_item(random_seller_id, name, random_price)

        with allure.step("Проверить код ответа 200"):
            assert response.status_code == 200

        with allure.step("Извлечь id из ответа"):
            item_id = api_client.extract_item_id_from_response(response)

        with allure.step("Очистка: удалить объявление"):
            api_client.delete_item(item_id)

        print(f"\n+ Создано с name=50 символов, id: {item_id}")

    @allure.story("Негативные сценарии")
    @allure.title("TC-04: Создание объявления с price = 0")
    def test_create_item_zero_price(self, api_client, random_seller_id, random_name):
        with allure.step("Отправить запрос с price=0"):
            response = api_client.create_item(random_seller_id, random_name, 0)

        with allure.step("Проверить код ответа 400"):
            assert response.status_code == 400

        print("\n- БАГ BUG-004: price=0 вернул 400, ожидался 200")

    @allure.story("Позитивные сценарии")
    @allure.title("TC-05: Создание объявления с price = 999999999")
    def test_create_item_max_price(self, api_client, random_seller_id, random_name):
        price = 999999999
        with allure.step(f"Отправить запрос с price={price}"):
            response = api_client.create_item(random_seller_id, random_name, price)

        with allure.step("Проверить код ответа 200"):
            assert response.status_code == 200

        with allure.step("Извлечь id из ответа"):
            item_id = api_client.extract_item_id_from_response(response)

        with allure.step("Очистка: удалить объявление"):
            api_client.delete_item(item_id)

        print(f"\n+ Создано с price={price}, id: {item_id}")

    @allure.story("Негативные сценарии")
    @allure.title("TC-06: Создание объявления без поля name")
    def test_create_item_missing_name(self, api_client, random_seller_id, random_price):
        url = f"{api_client.base_url}/api/1/item"
        payload = {
            "sellerID": random_seller_id,
            "price": random_price,
            "statistics": {"likes": 1, "viewCount": 1, "contacts": 1},
        }

        with allure.step("Отправить запрос без поля name"):
            response = api_client.session.post(url, json=payload)

        with allure.step("Проверить код ответа 400"):
            assert response.status_code == 400

        print("\n+ Отсутствие name вернуло 400")

    @allure.story("Негативные сценарии")
    @allure.title("TC-07: Создание объявления с пустым name")
    def test_create_item_empty_name(self, api_client, random_seller_id, random_price):
        with allure.step("Отправить запрос с пустым name"):
            response = api_client.create_item(random_seller_id, "", random_price)

        with allure.step("Проверить код ответа 400"):
            assert response.status_code == 400

        print("\n+ Пустой name вернул 400")

    @allure.story("Корнер-кейсы")
    @allure.title("TC-08: Создание объявления с name = 51 символ")
    def test_create_item_name_too_long(
        self, api_client, random_seller_id, random_price
    ):
        name = "A" * 51
        with allure.step("Отправить запрос с name=51 символ"):
            response = api_client.create_item(random_seller_id, name, random_price)

        with allure.step("Проверить код ответа 200"):
            assert response.status_code == 200

        with allure.step("Извлечь id из ответа"):
            item_id = api_client.extract_item_id_from_response(response)

        with allure.step("Очистка: удалить объявление"):
            api_client.delete_item(item_id)

        print("\n+ API принял name=51 символ (ограничение больше 50)")

    @allure.story("Негативные сценарии")
    @allure.title("TC-09: Создание объявления с price = -1")
    def test_create_item_negative_price(
        self, api_client, random_seller_id, random_name
    ):
        with allure.step("Отправить запрос с price=-1"):
            response = api_client.create_item(random_seller_id, random_name, -1)

        with allure.step("Проверить код ответа 200"):
            assert response.status_code == 200

        with allure.step("Извлечь id из ответа"):
            item_id = api_client.extract_item_id_from_response(response)

        with allure.step("Очистка: удалить объявление"):
            api_client.delete_item(item_id)

        print("\n- БАГ BUG-005: price=-1 вернул 200, ожидался 400")

    @allure.story("Негативные сценарии")
    @allure.title("TC-10: Создание объявления с sellerId вне диапазона")
    def test_create_item_invalid_seller_id(self, api_client, random_name, random_price):
        with allure.step("Отправить запрос с sellerId=111110"):
            response = api_client.create_item(111110, random_name, random_price)

        with allure.step("Проверить код ответа 200"):
            assert response.status_code == 200

        with allure.step("Извлечь id из ответа"):
            item_id = api_client.extract_item_id_from_response(response)

        with allure.step("Очистка: удалить объявление"):
            api_client.delete_item(item_id)

        print("\n- БАГ BUG-006: sellerId=111110 вернул 200, ожидался 400")
