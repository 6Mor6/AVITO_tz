# Тестирование API объявлений

Проект содержит автотесты для API микросервиса объявлений.  
Тесты написаны на Python с использованием pytest и requests.

---

## Что проверяется

- Создание объявления
- Получение объявления по ID
- Получение всех объявлений продавца
- Получение статистики по объявлению
- Удаление объявления
- Сквозные сценарии (E2E)

---

## Как запустить

### 1. Установить Python 3.11 или выше

Проверить версию:

```bash
python --version
```

### 2. Скачать проект

```bash
git clone <ссылка на репозиторий>
cd AVITO_tz
```

### 3. Создать виртуальное окружение (рекомендуется)

```bash
python -m venv venv
```

Активировать:

Windows:

```bash
venv\Scripts\activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

### 4. Установить зависимости

```bash
pip install -r requirements.txt
```

### 5. Запустить тесты

```bash
pytest tests/ -v -s
```

Если нужно запустить только один файл:

```bash
pytest tests/test_create_item.py -v -s
```

### Формат вывода

В консоли используются обозначения:

- `+` успешная операция

- `-` обнаружен баг (тест при этом может проходить, но с пометкой)

Пример:

```text
+ Создано объявление с id: e59a4209-96e7-4740-b164-20030638e235
- БАГ BUG-004: price=0 вернул 400, ожидался 200
```

## Запуск с Allure

### 1. Установить Allure

Windows (через Scoop):

```bash
scoop install allure
```

Или скачать вручную: https://github.com/allure-framework/allure2/releases

### 2. Запустить тесты с сохранением результатов

```bash
pytest tests/ --alluredir=allure-results -v
```

3. Сгенерировать отчет

```bash
allure generate allure-results -o allure-report --clean
```

4. Открыть отчет

```bash
allure open allure-report
```

Отчет откроется в браузере. Пример отчета сохранен в папке `artifacts/`.

## Структура проекта

```text
AVITO_tz/
├── artifacts/                 # Скриншоты и HTML пример отчета
│   ├── allure-report.png
│   └── allure-report.html
├── tests/                     # Автотесты
│   ├── conftest.py
│   ├── test_create_item.py
│   ├── test_get_item.py
│   ├── test_get_seller_items.py
│   ├── test_get_statistics.py
│   ├── test_delete_item.py
│   └── test_e2e.py
├── utils/                     # Вспомогательные модули
│   ├── api_client.py
│   └── generators.py
├── Задание_1.md               # Баги на скриншоте
├── TESTCASES.md               # Тест-кейсы для API
├── BUGS.md                    # Найденные баги
├── README.md                  # Инструкция
├── requirements.txt           # Зависимости
├── .flake8                    # Настройки flake8
└── .gitignore
```

## Примечания

- Тесты используют случайные sellerId в диапазоне 111111–999999
- При создании объявления поле statistics заполняется ненулевыми значениями из-за особенности API (см. BUG-001)
- После выполнения тестов данные автоматически удаляются через фикстуру test_item
- Если тест падает, в выводе будет видно, с каким багом связано падение

### Проверка стиля кода (flake8)

```bash
flake8 tests/ utils/
```

Настройки flake8 указаны в файле `.flake8`:

```text
максимальная длина строки — 100 символов
игнорируются ошибки E203, W503
```

### Баги

Найденные баги описаны в файле `BUGS.md`
