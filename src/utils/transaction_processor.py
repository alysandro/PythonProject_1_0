from src.utils.xlsx_reader import load_transactions_from_xlsx
from src.utils.logging_config import get_module_logger
from datetime import datetime

logger = get_module_logger('transaction_processor')

def process_transactions(start_date: datetime, end_date: datetime) -> tuple[list, list]:
    """
    Загружает и обрабатывает транзакции за указанный период.
    Возвращает данные по картам и топ-5 транзакций.
    """
    # Загружаем транзакции из Excel
    transactions = load_transactions_from_xlsx('operations.xls')
    if not transactions:
        logger.error("Не удалось загрузить транзакции из Excel-файла")
        return [], []

    logger.info("Найдено %d транзакций в файле", len(transactions))

    # Фильтрация транзакций по дате
    filtered_transactions = []
    for t in transactions:
        try:
            # Преобразуем строку даты в datetime, если нужно
            if isinstance(t['date'], str):
                t_date = datetime.strptime(t['date'], '%Y-%m-%d')
            else:
                t_date = t['date']

            if start_date <= t_date <= end_date:
                filtered_transactions.append(t)
        except (KeyError, ValueError, TypeError) as e:
            logger.warning("Пропускаем транзакцию с некорректной датой: %s", e)
            continue

    logger.info("Отфильтровано %d транзакций за период", len(filtered_transactions))

    # Агрегация по картам
    cards_data = {}
    for t in filtered_transactions:
        card = t.get('card_last_4', 'N/A')
        if card not in cards_data:
            cards_data[card] = {'total_spent': 0, 'count': 0}
        cards_data[card]['total_spent'] += t.get('amount', 0)
        cards_data[card]['count'] += 1

    cards_list = []
    for card, data in cards_data.items():
        cashback = data['total_spent'] / 100  # 1 рубль на 100 рублей
        cards_list.append({
            "last_digits": card,
            "total_spent": round(data['total_spent'], 2),
            "cashback": round(cashback, 2)
        })

    # Топ-5 транзакций по сумме
    top_transactions = sorted(
        filtered_transactions,
        key=lambda x: x.get('amount', 0),
        reverse=True
    )[:5]

    logger.info("Сформирован топ-5 транзакций")

    return cards_list, top_transactions
