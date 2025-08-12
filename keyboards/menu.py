from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def get_menu_keyboard() -> ReplyKeyboardMarkup:
    """Создает клавиатуру основного меню"""
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="📷 Сканировать штрих-код"),
                KeyboardButton(text="📋 Показать все номера")
            ],
            [
                KeyboardButton(text="🧹 Очистить данные"),
                KeyboardButton(text="ℹ️ Помощь")
            ]
        ],
        resize_keyboard=True,
        input_field_placeholder="Выберите действие..."
    )

def get_confirmation_keyboard() -> ReplyKeyboardMarkup:
    """Клавиатура для подтверждения очистки данных"""
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="✅ Да, очистить"),
                KeyboardButton(text="❌ Нет, отмена")
            ]
        ],
        resize_keyboard=True
    )
