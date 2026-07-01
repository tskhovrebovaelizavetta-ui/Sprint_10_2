import allure

from data.test_data import StatusCode


@allure.feature("Авторизация пользователя")
class TestAuthorization:

    @allure.title("Успешная авторизация ранее зарегистрированного пользователя")
    def test_signin_registered_user_succeeds(self, api_client, registered_user):
        response = api_client.login(
            registered_user["email"], registered_user["password"]
        )

        assert response.status_code in (StatusCode.OK, StatusCode.CREATED)
