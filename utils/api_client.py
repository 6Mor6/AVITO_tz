import requests
import re

BASE_URL = "https://qa-internship.avito.com"


class ApiClient:
    """Клиент для работы с API объявлений"""

    def __init__(self, base_url: str = BASE_URL):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update(
            {"Content-Type": "application/json", "Accept": "application/json"}
        )

    def create_item(self, seller_id: int, name: str, price: int) -> requests.Response:
        """Создание объявления POST /api/1/item"""
        payload = {
            "sellerID": seller_id,
            "name": name,
            "price": price,
            "statistics": {"likes": 1, "viewCount": 1, "contacts": 1},
        }
        url = f"{self.base_url}/api/1/item"
        return self.session.post(url, json=payload)

    def get_item_by_id(self, item_id: str) -> requests.Response:
        """Получение объявления по ID GET /api/1/item/:id"""
        url = f"{self.base_url}/api/1/item/{item_id}"
        return self.session.get(url)

    def get_items_by_seller(self, seller_id: int) -> requests.Response:
        """Получение всех объявлений продавца GET /api/1/:sellerID/item"""
        url = f"{self.base_url}/api/1/{seller_id}/item"
        return self.session.get(url)

    def get_statistics(self, item_id: str) -> requests.Response:
        """Получение статистики по объявлению GET /api/1/statistic/:id"""
        url = f"{self.base_url}/api/1/statistic/{item_id}"
        return self.session.get(url)

    def delete_item(self, item_id: str) -> requests.Response:
        """Удаление объявления DELETE /api/2/item/:id"""
        url = f"{self.base_url}/api/2/item/{item_id}"
        return self.session.delete(url)

    def extract_item_id_from_response(self, response: requests.Response) -> str:
        """Извлекает id из ответа сервера при создании объявления"""
        data = response.json()
        status_text = data.get("status", "")
        match = re.search(r"Сохранили объявление - ([\w-]+)", status_text)
        if not match:
            raise ValueError(f"Не удалось извлечь id из ответа: {status_text}")
        return match.group(1)
