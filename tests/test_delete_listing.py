import allure

from data.test_data import StatusCode


@allure.feature("Удаление объявления")
class TestDeleteListing:

    @allure.title("Успешное удаление своего объявления")
    def test_delete_own_listing_succeeds(self, api_client, created_listing):
        response = api_client.delete_listing(
            token=created_listing["token"],
            listing_id=created_listing["id"],
        )

        assert response.status_code == StatusCode.OK
