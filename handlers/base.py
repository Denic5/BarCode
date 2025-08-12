from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from keyboards.menu import get_menu_keyboard

router = Router()

@router.message(Command("start", "help"))
async def send_welcome(message: Message):
    """Обработчик команд start и help"""
    await message.answer(
        "🛠 Бот для учета серийных номеров\n\n"
        "Возможности:\n"
        "• Сканирование штрих-кодов\n"
        "• Хранение номеров в базе\n"
        "• Просмотр всего списка\n"
        "• Очистка данных\n\n"
        "Выберите действие в меню:",
        reply_markup=get_menu_keyboard()
    )
