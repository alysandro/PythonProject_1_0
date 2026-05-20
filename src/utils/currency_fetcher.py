import requests
from src.utils.logging_config import get_module_logger

logger = get_module_logger('currency_fetcher')

def get_currency_rates(currencies: list) -> list:
    """Получает курсы валют через API."""
    try:
        logger.info("Запрашиваем курсы валют: %s", ', '.join(currencies))
        response = requests.get(
            "https://api.exchangerate-api.com/v4/latest/RUB",
            timeout=10
        )
        response.raise_for_status()
        data = response.json()

        rates = []
        for curr in currencies:
            if curr in data['rates']:
                rates.append({
                    "currency": curr,
            "rate": round(data['rates'][curr], 2)
        })
            else:
                logger.warning(f"Курс для валюты {curr} не найден")

        logger.info("Получены курсы для %d валют", len(rates))
        return rates

    except requests.RequestException as e:
        logger.error("Ошибка при получении курсов валют: %s", e)
        return []
    except KeyError as e:
        logger.error("Неожиданная структура ответа API: %s", e)
        return []
