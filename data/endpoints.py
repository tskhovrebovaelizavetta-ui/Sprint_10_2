class Urls:
    """Базовые адреса тестируемого сервиса."""

    BASE_URL = "https://qa-desk.education-services.ru"
    API_URL = f"{BASE_URL}/api"


class Endpoints:
    """Эндпоинты API «Доска объявлений»."""

    SIGNUP = "/signup"
    SIGNIN = "/signin"
    CREATE_LISTING = "/create-listing"
    UPDATE_OFFER = "/update-offer"   # /update-offer/{id}, метод PATCH
    LISTINGS = "/listings"           # /listings/{id}, метод DELETE
