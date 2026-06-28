import time
import uuid


def generate_email() -> str:
    """Возвращает уникальный email для каждого вызова.

    Уникальность обеспечивается меткой времени и случайным сегментом uuid,
    что исключает коллизии при параллельном или повторном запуске тестов.
    """
    unique_part = f"{int(time.time() * 1000)}{uuid.uuid4().hex[:8]}"
    return f"autotest_{unique_part}@yandex.ru"
