import allure

from data.test_data import StatusCode, UserData
from utils.data_generator import generate_email


@allure.feature("Регистрация пользователя")
class TestRegistration:

    @allure.title("Успешная регистрация нового пользователя с уникальным email")
    def test_signup_with_unique_email_succeeds(self, api_client):
        email = generate_email()
        response = api_client.register(email, UserData.DEFAULT_PASSWORD)

        assert response.status_code in (StatusCode.OK, StatusCode.CREATED)

    @allure.title("Повторная регистрация уже существующего пользователя")
    def test_signup_with_existing_email_fails(self, api_client, existing_user):
        response = api_client.register(
            existing_user["email"], existing_user["password"]
        )

        assert response.status_code in (
            StatusCode.BAD_REQUEST,
            StatusCode.CONFLICT,
        )
