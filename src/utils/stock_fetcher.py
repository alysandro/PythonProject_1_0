import requests
from src.utils.logging_config import get_module_logger

logger = get_module_logger('stock_fetcher')

def get_stock_prices(stocks: list, api_key: str) -> list:
    """Получает цены на акции через API (например, Alpha Vantage)."""
    base_url = "https://www.alphavantage.co/query"
    prices = []

    for stock in stocks:
        try:
            logger.info("Запрашиваем цену для акции: %s", stock)
            params = {
                "function": "GLOBAL_QUOTE",
                "symbol": stock,
                "apikey": api_key
            }
            response = requests.get(base_url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()

            if 'Global Quote' in data:
                price = float(data['Global Quote']['05. price'])
                prices.append({
                    "stock": stock,
            "price": round(price, 2)
        })
                logger.info("Цена для %s: %.2f", stock, price)
            else:
                logger.warning("Данные для акции %s не найдены", stock)
        except requests.RequestException as e:
            logger.error("Ошибка при получении цены для %s: %s", stock, e)
            continue
        except (KeyError, ValueError) as e:
            logger.error("Ошибка парсинга данных для %s: %s", stock, e)
            continue

    logger.info("Получены цены для %d акций", len(prices))
    return prices
