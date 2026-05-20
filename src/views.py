import json
from datetime import datetime
from typing import Dict

from src.utils.time_utils import get_greeting, parse_date_string, get_month_range
from src.utils.transaction_processor import process_transactions
from src.utils.currency_fetcher import get_currency_rates
from src.utils.stock_fetcher import get_stock_prices
from src.utils.logging_config import get_module_logger

logger = get_module_logger('views_log')

def generate_json_response(date_time_str: str, api_key: str) -> Dict:
    """
    Генерирует JSON-ответ для веб-страницы по входной дате и времени.
    """
    try:
        # 1. Парсинг входной даты
        target_date = parse_date_string(date_time_str)
        start_date, end_date = get_month_range(target_date)

        logger.info(
            "Обрабатываем период с %s по %s",
            start_date.strftime('%Y-%m-%d'),
            end_date.strftime('%Y-%m-%d')
        )

        # 2. Приветствие
        greeting = get_greeting(target_date.hour)

        # 3. Загрузка настроек пользователя
        with open('user_settings.json', 'r') as f:
            user_settings = json.load(f)
        currencies = user_settings['user_currencies']
        stocks = user_settings['user_stocks']

        logger.info("Загружены настройки пользователя: валюты=%s, акции=%s", currencies, stocks)

        # 4. Обработка транзакций
        cards_data, top_transactions = process_transactions(start_date, end_date)

        # 5. Получение курсов валют
        currency_rates = get_currency_rates(currencies)

        # 6. Получение цен на акции
        stock_prices = get_stock_prices(stocks, api_key)

        # 7. Формирование JSON-ответа
        response = {
            "greeting": greeting,
            "cards": cards_data,
            "top_transactions": top_transactions,
            "currency_rates": currency_rates,
            "stock_prices": stock_prices
        }

        logger.info("JSON-ответ успешно сформирован")
        return response

    except Exception as e:
        logger.exception("Ошибка при генерации JSON-ответа: %s", str(e))
        return {"error": f"Ошибка при генерации ответа: {str(e)}"}
