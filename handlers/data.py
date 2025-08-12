from aiogram import Router, F
from aiogram.types import Message
from services.storage_service import StorageService
from keyboards.menu import get_menu_keyboard, get_confirmation_keyboard
import logging

router = Router()
storage = StorageService()


@router.message(F.text == "📋 Показать все номера")
async def send_data_table(message: Message):
    """Отправляет данные в виде форматированного текста"""
    try:
        success, data = storage.get_all_data()

        if not success:
            await message.answer(data, reply_markup=get_menu_keyboard())
            return

        table = "<pre>"
        table += "ID | Серийный номер    | Дата добавления\n"
        table += "----------------------------------------\n"

        for line in data[1:]:
            parts = line.strip().split('|')
            table += f"{parts[0]:<3} | {parts[1]:<16} | {parts[2]}\n"

        table += "</pre>"

        await message.answer(table, parse_mode='HTML', reply_markup=get_menu_keyboard())

    except Exception as e:
        logging.error(f"Ошибка формирования таблицы: {e}")
        await message.answer(
            "❌ Ошибка при формировании отчета",
            reply_markup=get_menu_keyboard()
        )


@router.message(F.text == "🧹 Очистить данные")
async def ask_clear_confirmation(message: Message):
    """Запрос подтверждения очистки"""
    await message.answer(
        "⚠️ Вы уверены что хотите удалить ВСЕ данные?",
        reply_markup=get_confirmation_keyboard()
    )


@router.message(F.text == "✅ Да, очистить")
async def clear_data(message: Message):
    """Очистка всех данных"""
    try:
        if storage.clear_data():
            await message.answer(
                "✅ Все данные удалены",
                reply_markup=get_menu_keyboard()
            )
        else:
            await message.answer(
                "❌ Ошибка при очистке",
                reply_markup=get_menu_keyboard()
            )
    except Exception as e:
        logging.error(f"Ошибка очистки: {e}")
        await message.answer(
            "❌ Критическая ошибка при очистке",
            reply_markup=get_menu_keyboard()
        )


@router.message(F.text == "❌ Нет, отмена")
async def cancel_clear(message: Message):
    """Отмена очистки"""
    await message.answer(
        "Действие отменено",
        reply_markup=get_menu_keyboard()
    )
