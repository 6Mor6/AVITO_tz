import random
import string

SELLER_ID_MIN = 111111
SELLER_ID_MAX = 999999


def generate_seller_id() -> int:
    """Генерирует случайный sellerId в диапазоне 111111-999999"""
    return random.randint(SELLER_ID_MIN, SELLER_ID_MAX)


def generate_name(length: int = 10) -> str:
    """Генерирует случайное имя объявления"""
    letters = string.ascii_letters
    return "".join(random.choice(letters) for _ in range(length))


def generate_price(min_value: int = 1, max_value: int = 100000) -> int:
    """Генерирует случайную цену"""
    return random.randint(min_value, max_value)
