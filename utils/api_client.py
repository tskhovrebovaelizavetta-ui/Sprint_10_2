import requests
from requests_toolbelt.multipart.encoder import MultipartEncoder

from data.endpoints import Urls, Endpoints


class ApiClient:
    """Логические методы для работы с API «Доска объявлений».

    Все запросы инкапсулированы здесь, чтобы тесты и фикстуры не обращались
    к requests напрямую и не дублировали построение url.
    """

    def __init__(self):
        self.base_url = Urls.API_URL
        # У сервиса самоподписанный сертификат, проверку отключаем.
        self.verify = False

    def register(self, email: str, password: str) -> requests.Response:
        payload = {
            "email": email,
            "password": password,
            "submitPassword": password,
        }
        return requests.post(
            f"{self.base_url}{Endpoints.SIGNUP}",
            json=payload,
            verify=self.verify,
        )

    def login(self, email: str, password: str) -> requests.Response:
        payload = {"email": email, "password": password}
        return requests.post(
            f"{self.base_url}{Endpoints.SIGNIN}",
            json=payload,
            verify=self.verify,
        )

    @staticmethod
    def _auth_headers(token: str) -> dict:
        return {"Authorization": f"Bearer {token}"}

    def create_listing(
        self,
        token: str,
        name: str,
        category: str,
        description: str,
        city: str,
        condition: str,
        price: str,
        image_path: str,
    ) -> requests.Response:
        # Форма публикации отправляется как multipart/form-data,
        # файл уходит в поле "images" (как во фронтовом Payload),
        # поэтому собираем тело через MultipartEncoder.
        with open(image_path, "rb") as image:
            encoder = MultipartEncoder(
                fields={
                    "name": name,
                    "category": category,
                    "condition": condition,
                    "city": city,
                    "description": description,
                    "price": price,
                    "images": ("listing.png", image, "image/png"),
                }
            )
            headers = self._auth_headers(token)
            headers["Content-Type"] = encoder.content_type
            return requests.post(
                f"{self.base_url}{Endpoints.CREATE_LISTING}",
                data=encoder,
                headers=headers,
                verify=self.verify,
            )

    def update_offer(
        self, token: str, offer_id: int, fields: dict
    ) -> requests.Response:
        # Сервер на PATCH требует полный набор обязательных полей,
        # иначе отвечает 400 ("... cannot be null"). Поэтому тело
        # должно содержать name/category/condition/city/description/price.
        return requests.patch(
            f"{self.base_url}{Endpoints.UPDATE_OFFER}/{offer_id}",
            json=fields,
            headers=self._auth_headers(token),
            verify=self.verify,
        )

    def delete_listing(self, token: str, listing_id: int) -> requests.Response:
        return requests.delete(
            f"{self.base_url}{Endpoints.LISTINGS}/{listing_id}",
            headers=self._auth_headers(token),
            verify=self.verify,
        )
