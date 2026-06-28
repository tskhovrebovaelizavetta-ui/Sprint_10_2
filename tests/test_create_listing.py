import allure

from data.test_data import ListingData, StatusCode


@allure.feature("Создание объявления")
class TestCreateListing:

    @allure.title("Успешное создание объявления в категории «Хобби»")
    def test_create_listing_succeeds(
        self, api_client, registered_user, image_path
    ):
        response = api_client.create_listing(
            token=registered_user["token"],
            name=ListingData.NAME,
            category=ListingData.CATEGORY,
            description=ListingData.DESCRIPTION,
            city=ListingData.CITY,
            condition=ListingData.CONDITION,
            price=ListingData.PRICE,
            image_path=image_path,
        )

        assert response.status_code in (StatusCode.OK, StatusCode.CREATED)
