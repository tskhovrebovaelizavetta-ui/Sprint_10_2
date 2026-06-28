from requests import Response


def extract_token(response: Response) -> str:
    """Достаёт JWT-токен из ответа signup/signin.

    Структура ответов отличается:
      signup -> {"access_token": {"access_token": "<jwt>"}}
      signin -> {"token": {"access_token": "<jwt>"}}
    Берём внешний контейнер по доступному ключу и из него access_token.
    """
    body = response.json()
    container = body.get("access_token") or body["token"]
    return container["access_token"]


def extract_listing_id(response: Response) -> int:
    """Достаёт идентификатор созданного объявления из ответа.

    Ответ create-listing содержит id на верхнем уровне:
      {"id": 1, "name": ..., "owner": 35, ...}
    """
    return response.json()["id"]
