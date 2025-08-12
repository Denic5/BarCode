import os
import logging
from datetime import datetime
from typing import Tuple, Union, List
from config import Config


class StorageService:
    def __init__(self, file_path: str = Config.DATA_FILE):
        """
        Инициализация сервиса хранения данных

        Args:
            file_path: Путь к файлу для хранения данных
        """
        self.file_path = file_path
        self._ensure_file_exists()

    def _ensure_file_exists(self) -> None:
        """Создает файл данных с заголовками, если он не существует"""
        try:
            if not os.path.exists(self.file_path):
                os.makedirs(os.path.dirname(self.file_path), exist_ok=True)
                with open(self.file_path, 'w', encoding='utf-8') as f:
                    f.write("ID|Серийный номер|Дата добавления\n")
                logging.info("Файл данных создан")
        except Exception as e:
            logging.error(f"Ошибка создания файла: {e}")
            raise

    def save_serial(self, serial_number: str) -> Tuple[bool, str]:
        """
        Сохраняет серийный номер в хранилище

        Args:
            serial_number: Строка с серийным номером

        Returns:
            Кортеж (успех, сообщение)
        """
        try:
            # Проверка на дубликат
            if self._is_duplicate(serial_number):
                return False, "⚠️ Этот номер уже есть в базе"

            # Получаем новый ID
            new_id = self._get_next_id()

            # Формируем строку для записи
            record = f"{new_id}|{serial_number}|{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"

            # Атомарная запись в файл
            with open(self.file_path, 'a', encoding='utf-8') as f:
                f.write(record)

            logging.info(f"Сохранен номер: {serial_number} с ID {new_id}")
            return True, "✅ Номер успешно сохранен"

        except Exception as e:
            logging.error(f"Ошибка сохранения: {e}")
            return False, "❌ Ошибка при сохранении"

    def _is_duplicate(self, serial_number: str) -> bool:
        """
        Проверяет наличие дубликата номера

        Args:
            serial_number: Номер для проверки

        Returns:
            True если дубликат существует
        """
        try:
            if not os.path.exists(self.file_path):
                return False

            with open(self.file_path, 'r', encoding='utf-8') as f:
                for line in f.readlines()[1:]:  # Пропускаем заголовок
                    if serial_number == line.split('|')[1].strip():
                        return True
            return False
        except Exception as e:
            logging.error(f"Ошибка проверки дубликата: {e}")
            return True  # В случае ошибки считаем что дубликат есть

    def _get_next_id(self) -> int:
        """
        Генерирует следующий ID для новой записи

        Returns:
            Следующий доступный ID
        """
        try:
            if not os.path.exists(self.file_path):
                return 1

            with open(self.file_path, 'r', encoding='utf-8') as f:
                lines = f.readlines()
                if len(lines) <= 1:  # Только заголовок
                    return 1
                last_id = int(lines[-1].split('|')[0])
                return last_id + 1
        except Exception as e:
            logging.error(f"Ошибка генерации ID: {e}")
            return 1  # Возвращаем 1 в случае ошибки

    def get_all_data(self) -> Tuple[bool, Union[List[str], str]]:
        """
        Получает все данные из хранилища

        Returns:
            Кортеж (успех, данные или сообщение об ошибке)
        """
        try:
            if not os.path.exists(self.file_path):
                return False, "📭 Файл данных не найден"

            with open(self.file_path, 'r', encoding='utf-8') as f:
                lines = f.readlines()
                if len(lines) <= 1:
                    return False, "📭 Нет сохраненных данных"
                return True, lines
        except Exception as e:
            logging.error(f"Ошибка чтения данных: {e}")
            return False, "❌ Ошибка при чтении данных"

    def clear_data(self) -> bool:
        """
        Очищает все данные, оставляя только заголовок

        Returns:
            True если очистка прошла успешно
        """
        try:
            with open(self.file_path, 'w', encoding='utf-8') as f:
                f.write("ID|Серийный номер|Дата добавления\n")
            logging.info("Данные успешно очищены")
            return True
        except Exception as e:
            logging.error(f"Ошибка очистки данных: {e}")
            return False

    def get_stats(self) -> dict:
        """
        Возвращает статистику по сохраненным данным

        Returns:
            Словарь с статистикой:
            {
                'total': общее количество записей,
                'last_added': дата последнего добавления,
                'file_size': размер файла в байтах
            }
        """
        stats = {'total': 0, 'last_added': None, 'file_size': 0}
        try:
            if os.path.exists(self.file_path):
                stats['file_size'] = os.path.getsize(self.file_path)
                with open(self.file_path, 'r', encoding='utf-8') as f:
                    lines = f.readlines()
                    if len(lines) > 1:
                        stats['total'] = len(lines) - 1  # Исключаем заголовок
                        last_line = lines[-1].split('|')
                        if len(last_line) >= 3:
                            stats['last_added'] = last_line[2].strip()
        except Exception as e:
            logging.error(f"Ошибка получения статистики: {e}")

        return stats
