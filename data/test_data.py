class UserData:
    """Тестовые данные пользователя."""

    DEFAULT_PASSWORD = "123456789"
    EXISTING_EMAIL = "existing_user_desk@yandex.ru"


class ListingData:
    """Тестовые данные объявления."""

    NAME = "Ужин для семьи"
    CATEGORY = "Хобби"
    DESCRIPTION = (
        "Ужин для семьи включает три смены блюд: первое второе и компот"
    )
    CITY = "Москва"
    CONDITION = "Новый"
    PRICE = "10000"

    UPDATED_NAME = "Обновлённое название объявления"
    UPDATED_PRICE = "25000"

    # ВЫНЕСЛИ ТЕСТОВЫЕ ДАННЫЕ СНАРУЖИ (Замечание ревьюера №3)
    PRECONDITION_FIELDS = {
        "name": "Объявление для предусловия",
        "category": "Хобби",
        "condition": "Новый",
        "city": "Москва",
        "description": "Описание объявления для предусловия теста",
        "price": "5000",
    }


class StatusCode:
    """Ожидаемые коды ответов."""

    OK = 200
    CREATED = 201
    BAD_REQUEST = 400
    UNAUTHORIZED = 401
    FORBIDDEN = 403
    CONFLICT = 409
