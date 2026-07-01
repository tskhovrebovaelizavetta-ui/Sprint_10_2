import allure

from data.test_data import ListingData, StatusCode


@allure.feature("Редактирование объявления")
class TestUpdateOffer:

    @allure.title("Успешное редактирование поля своего объявления")
    def test_update_own_offer_succeeds(self, api_client, created_listing):
        # PATCH требует полный набор полей: берём исходные и меняем цену.
        fields = {**created_listing["fields"], "price": ListingData.UPDATED_PRICE}
        response = api_client.update_offer(
            token=created_listing["token"],
            offer_id=created_listing["id"],
            fields=fields,
        )

        assert response.status_code == StatusCode.OK

    @allure.title("Редактирование чужого объявления недоступно")
    def test_update_foreign_offer_forbidden(
        self, api_client, created_listing, second_user
    ):
        # Объявление создано владельцем из created_listing, а правку
        # выполняем токеном второго, независимого пользователя.
        fields = {**created_listing["fields"], "name": ListingData.UPDATED_NAME}
        response = api_client.update_offer(
            token=second_user["token"],
            offer_id=created_listing["id"],
            fields=fields,
        )

        assert response.status_code in (
            StatusCode.FORBIDDEN,
            StatusCode.UNAUTHORIZED,
        )
