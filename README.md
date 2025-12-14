# AT_GitHub - Автоматизация тестирования GitHub

Проект автоматизированного тестирования функциональности GitHub через UI (Selenium WebDriver) и API (REST).

## 📋 Описание проекта

Проект реализует автоматизированное тестирование основных операций с репозиториями GitHub:
- **UI тесты**: авторизация, создание, редактирование, удаление репозиториев через веб-интерфейс
- **API тесты**: CRUD операции с репозиториями через GitHub REST API
- **Ссылка на проект**: https://muchonas.yonote.ru/share/591b2855-08ce-4821-9adb-4b2eec1db89b

### Покрываемая функциональность

**UI (Selenium WebDriver):**
- Авторизация на GitHub
- Создание нового репозитория
- Изменение имени репозитория
- Изменение видимости репозитория (public/private)
- Удаление репозитория

**API (REST):**
- Получение списка репозиториев
- Получение информации о репозитории (с/без аутентификации)
- Создание приватного репозитория
- Удаление репозитория

## 🏗️ Структура проекта

```
AT_GitHub/
├── api_pages/              # API слой для работы с GitHub API
│   ├── __init__.py
│   └── RepositoryApi.py    # Методы для работы с репозиториями
│
├── pages/                  # Page Object Model для UI тестов
│   ├── __init__.py
│   ├── login_page.py       # Страница авторизации
│   ├── home_page.py        # Главная страница
│   ├── new_repo_page.py    # Страница создания репозитория
│   ├── repo_page.py        # Страница репозитория
│   ├── repositories_page.py # Список репозиториев
│   └── settings_page.py    # Настройки репозитория
│
├── test/                   # Тесты
│   ├── __init__.py
│   ├── conftest.py         # Fixtures и настройки pytest
│   ├── test_ui.py          # UI тесты
│   └── test_api.py         # API тесты
│
├── allure-result/          # Результаты тестов для Allure (генерируется)
├── .env                    # Переменные окружения (не в git)
├── pytest.ini              # Конфигурация pytest
├── requirements.txt        # Зависимости проекта
└── README.md              # Документация проекта
```

## 🛠️ Технологии

- **Python 3.x**
- **Pytest** - фреймворк для тестирования
- **Selenium WebDriver** - автоматизация UI тестов
- **Requests** - работа с REST API
- **Allure** - генерация отчетов
- **python-dotenv** - управление переменными окружения

## 📦 Установка и настройка

### 1. Клонирование репозитория

```bash
git clone <repository-url>
cd AT_GitHub
```

### 2. Создание виртуального окружения

```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# Linux/MacOS
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Установка зависимостей

```bash
pip install -r requirements.txt
```

**requirements.txt должен содержать:**
```
pytest==8.4.1
selenium
requests
python-dotenv
allure-pytest
```

### 4. Настройка переменных окружения

Создайте файл `.env` в корне проекта:

```env
BASE_URL=https://api.github.com
GITHUB_USERNAME=ваш_логин
GITHUB_PASSWORD=ваш_пароль
GITHUB_TOKEN=ваш_токен
```

**Получение GitHub Token:**
1. GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Generate new token (classic)
3. Выберите scopes: `repo`, `delete_repo`
4. Скопируйте токен в `.env`

### 5. Установка ChromeDriver

Selenium требует ChromeDriver. Варианты установки:

**Автоматически (рекомендуется):**
```bash
pip install webdriver-manager
```

Добавьте в `conftest.py`:
```python
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
```

**Вручную:**
- Скачайте ChromeDriver: https://chromedriver.chromium.org/
- Добавьте в PATH системы

### 6. Установка Allure (для отчетов)

**Windows (через Scoop):**
```powershell
scoop install allure
```

**Windows (через Chocolatey):**
```powershell
choco install allure
```

**Linux:**
```bash
sudo apt-add-repository ppa:qameta/allure
sudo apt-get update
sudo apt-get install allure
```

**MacOS:**
```bash
brew install allure
```

## 🚀 Запуск тестов

### Запуск всех тестов

```bash
pytest
```

### Запуск только UI тестов

```bash
pytest -m ui_test
```

### Запуск только API тестов

```bash
pytest -m api_test
```

### Запуск конкретного файла

```bash
pytest test/test_ui.py
pytest test/test_api.py
```

### Запуск конкретного теста

```bash
pytest test/test_ui.py::TestUi::test_login
pytest test/test_api.py::TestApi::test_create_private_repository
```

### Запуск с подробным выводом

```bash
pytest -v
pytest -vv
pytest -s  # показывать print() в консоли
```

### Параллельный запуск (быстрее)

```bash
pip install pytest-xdist
pytest -n 4  # 4 потока
```

## 📊 Просмотр отчетов Allure

### Генерация и открытие отчета

```bash
# Запуск тестов (результаты сохраняются в allure-result/)
pytest

# Открытие отчета в браузере
allure serve allure-result
```

### Генерация статического HTML отчета

```bash
# Генерация отчета
allure generate allure-result -o allure-report --clean

# Открытие отчета
allure open allure-report
```

## 🧪 Описание тестов

### UI тесты (test_ui.py)

| Тест | Описание |
|------|----------|
| `test_login` | Проверка авторизации на GitHub |
| `test_new_repo` | Создание нового репозитория через UI |
| `test_rename_repo` | Изменение имени репозитория |
| `test_change_visibility_for_private` | Изменение видимости на private |
| `test_delete_repo` | Удаление репозитория |

### API тесты (test_api.py)

| Тест | Описание |
|------|----------|
| `test_get_repository_list` | Получение списка репозиториев |
| `test_get_private_repository_with_authentification` | Доступ к приватному репо с токеном |
| `test_get_private_repository_without_authentification` | Доступ к приватному репо без токена (должен вернуть 404) |
| `test_create_private_repository` | Создание приватного репозитория |
| `test_delete_repository` | Удаление репозитория |

## 🔧 Конфигурация pytest

**pytest.ini:**
```ini
[pytest]
markers =
    ui_test: тесты для тестирования GitHub через UI
    api_test: тесты для тестирования GitHub через API

addopts = --alluredir=allure-result --clean-alluredir
```

**Параметры:**
- `--alluredir=allure-result` - папка для результатов Allure
- `--clean-alluredir` - очистка папки перед запуском

## 📝 Fixtures (conftest.py)

Основные фикстуры:

| Fixture | Описание |
|---------|----------|
| `driver` | Инициализация WebDriver, открытие GitHub |
| `login_page` | Page Object для страницы авторизации |
| `home_page` | Page Object для главной страницы |
| `repository_api` | API клиент для работы с репозиториями |
| `create_repo` | Создает тестовый репозиторий (setup) |
| `delete_repository` | Удаляет репозиторий после теста (teardown) |
| `create_delete_private_repo` | Создает и удаляет приватный репозиторий |


## 📚 Дополнительные ресурсы

- [Pytest Documentation](https://docs.pytest.org/)
- [Selenium Documentation](https://www.selenium.dev/documentation/)
- [GitHub REST API](https://docs.github.com/en/rest)
- [Allure Framework](https://docs.qameta.io/allure/)

## 👤 Автор

Анастасия Евчук

## 📄 Лицензия

Проект создан в учебных целях