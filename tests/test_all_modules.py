import unittest
from datetime import datetime
import sys
import os

# Добавляем корень проекта в PYTHONPATH, если его там нет
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

# Исправленные импорты с учётом src
from src.utils.xlsx_reader import load_transactions_from_xlsx
from src.utils.transaction_processor import process_transactions
from src.utils.time_utils import parse_date_string, get_month_range
from src.views import generate_json_response  # Обратите внимание: src.views

class TestAllModules(unittest.TestCase):

    def test_full_flow(self):
        """Тестирует полный цикл работы системы."""
        print("=== ТЕСТИРОВАНИЕ СИСТЕМЫ ===")

        # Тест загрузки транзакций
        transactions = load_transactions_from_xlsx('operations.xls')
        self.assertIsNotNone(transactions, "Транзакции не загружены")
        print(f"Загружено транзакций: {len(transactions)}")

        # Тест обработки транзакций
        target_date = parse_date_string("2023-10-15 14:30:00")
        start_date, end_date = get_month_range(target_date)
        cards, top_trans = process_transactions(start_date, end_date)
        self.assertIsNotNone(cards, "Данные по картам не сформированы")
        self.assertIsNotNone(top_trans, "Топ-транзакции не сформированы")
        print(f"Обработано карт: {len(cards)}")
        print(f"Топ-5 транзакций: {len(top_trans)}")

        # Тест генерации JSON
        response = generate_json_response("2023-10-15 14:30:00", "test_api_key")
        self.assertIn("greeting", response, "В ответе отсутствует приветствие")
        self.assertIn("cards", response, "В ответе отсутствуют данные по картам")
        print(f"JSON-ответ содержит {len(response)} ключей")

if __name__ == "__main__":
    unittest.main()
