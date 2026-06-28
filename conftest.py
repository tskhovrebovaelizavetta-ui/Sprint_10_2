from pathlib import Path

import pytest
import urllib3

from data.test_data import UserData
from utils.api_client import ApiClient
from utils.data_generator import generate_email
from utils.response_helpers import extract_token, extract_listing_id

# Сервис без валидного SSL-сертификата — глушим предупреждения urllib3.
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

APP_DIR = Path(__file__).parent
IMAGE_PATH = str(APP_DIR / "assets" / "listing.png")


@pytest.fixture
def api_client() -> ApiClient:
    return ApiClient()


@pytest.fixture
def registered_user(api_client) -> dict:
    """Регистрирует нового пользователя с уникальным email."""
    email = generate_email()
    password = UserData.DEFAULT_PASSWORD
    response = api_client.register(email, password)
    token = extract_token(response)
    return {"email": email, "password": password, "token": token}


@pytest.fixture
def second_user(api_client) -> dict:
    """Регистрирует второго независимого пользователя.

    Нужен для сценария редактирования чужого объявления: его токен
    заведомо принадлежит не владельцу объявления.
    """
    email = generate_email()
    password = UserData.DEFAULT_PASSWORD
    response = api_client.register(email, password)
    token = extract_token(response)
    return {"email": email, "password": password, "token": token}


@pytest.fixture
def existing_user(api_client) -> dict:
    """Гарантирует наличие пользователя с заранее известным email в БД.

    Нужен для негативного сценария повторной регистрации: первый вызов
    может как зарегистрировать пользователя, так и встретить уже
    существующего — в обоих случаях email после фикстуры точно есть в БД.
    """
    email = UserData.EXISTING_EMAIL
    password = UserData.DEFAULT_PASSWORD
    api_client.register(email, password)
    return {"email": email, "password": password}


@pytest.fixture
def created_listing(api_client, registered_user) -> dict:
    """Создаёт объявление под токеном нового пользователя.

    Возвращает id, токен владельца и полный набор полей объявления —
    он нужен тестам редактирования, т.к. PATCH требует все поля сразу.
    """
    fields = {
        "name": "Объявление для предусловия",
        "category": "Хобби",
        "condition": "Новый",
        "city": "Москва",
        "description": "Описание объявления для предусловия теста",
        "price": "5000",
    }
    response = api_client.create_listing(
        token=registered_user["token"],
        image_path=IMAGE_PATH,
        **fields,
    )
    listing_id = extract_listing_id(response)
    return {
        "id": listing_id,
        "token": registered_user["token"],
        "owner": registered_user,
        "fields": fields,
    }


@pytest.fixture
def image_path() -> str:
    return IMAGE_PATH
