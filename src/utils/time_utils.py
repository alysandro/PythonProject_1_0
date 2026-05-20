from datetime import datetime
from src.utils.logging_config import get_module_logger

logger = get_module_logger('time_utils')

def get_greeting(hour: int) -> str:
    """Возвращает приветствие в зависимости от времени суток."""
    try:
        if 5 <= hour < 12:
            greeting = "Доброе утро"
        elif 12 <= hour < 18:
            greeting = "Добрый день"
        elif 18 <= hour < 22:
            greeting = "Добрый вечер"
        else:
            greeting = "Доброй ночи"

        logger.debug("Сформировано приветствие для часа %d: %s", hour, greeting)
        return greeting
    except Exception as e:
        logger.error("Ошибка при формировании приветствия: %s", e)
        return "Здравствуйте"

def parse_date_string(date_str: str) -> datetime:
    """Парсит строку даты в объект datetime."""
    try:
        parsed_date = datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")
        logger.debug("Дата успешно распарсена: %s", parsed_date)
        return parsed_date
    except ValueError as e:
        logger.error("Некорректный формат даты '%s': %s", date_str, e)
        raise ValueError(f"Некорректный формат даты: {date_str}. Ожидаемый формат: YYYY-MM-DD HH:MM:SS")

def get_month_range(date: datetime) -> tuple[datetime, datetime]:
    """Возвращает начало и конец месяца для заданной даты."""
    try:
        start_of_month = date.replace(day=1, hour=0, minute=0, second=0, microsecond=0)

        # Расчёт конца месяца
        if date.month == 12:
            end_of_month = datetime(date.year + 1, 1, 1)
        else:
            end_of_month = datetime(date.year, date.month + 1, 1)

        logger.debug(
            "Диапазон дат: с %s по %s",
            start_of_month.strftime('%Y-%m-%d'),
            end_of_month.strftime('%Y-%m-%d')
        )
        return start_of_month, end_of_month
    except Exception as e:
        logger.error("Ошибка при расчёте диапазона дат: %s", e)
        raise
