from aiogram import Router, F
from aiogram.types import Message, ReplyKeyboardRemove
from io import BytesIO
from PIL import Image
from services.barcode_service import decode_barcode
from services.storage_service import StorageService
from keyboards.menu import get_menu_keyboard
import logging

router = Router()
storage = StorageService()


@router.message(F.text == "2 - Сканирование штрих-кода")
async def handle_scan_request(message: Message):
    await message.answer(
        "📷 Отправьте фото штрих-кода",
        reply_markup=ReplyKeyboardRemove()
    )


@router.message(F.photo)
async def handle_barcode_photo(message: Message):
    try:
        # Получаем и обрабатываем фото
        photo = message.photo[-1]
        file = await message.bot.get_file(photo.file_id)
        image_data = await message.bot.download_file(file.file_path)
        image = Image.open(BytesIO(image_data.read()))

        # Декодируем штрих-код
        barcode = decode_barcode(image)
        if not barcode:
            await message.answer(
                "❌ Не удалось распознать штрих-код",
                reply_markup=get_menu_keyboard()
            )
            return

        # Сохраняем в хранилище
        success, response = storage.save_serial(barcode)
        await message.answer(response, reply_markup=get_menu_keyboard())

    except Exception as e:
        logging.error(f"Ошибка обработки фото: {e}")
        await message.answer(
            "❌ Ошибка обработки изображения",
            reply_markup=get_menu_keyboard()
        )
