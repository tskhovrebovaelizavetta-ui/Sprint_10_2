from pathlib import Path

import pytest
import urllib3

from data.test_data import UserData, ListingData
from utils.api_client import ApiClient
from utils.data_generator import generate_email
from utils.response_helpers import extract_token, extract_listing_id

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
    """Регистрирует второго независимого пользователя."""
    email = generate_email()
    password = UserData.DEFAULT_PASSWORD
    response = api_client.register(email, password)
    token = extract_token(response)
    return {"email": email, "password": password, "token": token}


@pytest.fixture
def existing_user(api_client) -> dict:
    """Гарантирует наличие пользователя с заранее известным email в БД."""
    email = UserData.EXISTING_EMAIL
    password = UserData.DEFAULT_PASSWORD
    api_client.register(email, password)
    return {"email": email, "password": password}


@pytest.fixture
def created_listing(api_client, registered_user) -> dict:
    """Создаёт объявление и автоматически удаляет его после теста (Замечание ревьюера №1)."""
    # Используем внешние данные (Замечание ревьюера №3)
    fields = ListingData.PRECONDITION_FIELDS.copy()
    
    response = api_client.create_listing(
        token=registered_user["token"],
        image_path=IMAGE_PATH,
        **fields,
    )
    listing_id = extract_listing_id(response)
    
    # Возвращаем данные в тест
    yield {
        "id": listing_id,
        "token": registered_user["token"],
        "owner": registered_user,
        "fields": fields,
    }
    
    # Очистка базы данных от созданного объявления
    if listing_id:
        try:
            # Вызываем метод удаления ОБЪЯВЛЕНИЯ (вместо удаления юзера)
            api_client.delete_listing(token=registered_user["token"], listing_id=listing_id)
        except Exception:
            pass 


@pytest.fixture
def image_path() -> str:
    return IMAGE_PATH
