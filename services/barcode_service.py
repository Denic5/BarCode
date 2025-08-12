from PIL import Image
import pyzbar.pyzbar as pyzbar
import logging

def decode_barcode(image: Image.Image) -> str | None:
    """Декодирует штрих-код из изображения"""
    try:
        gray = image.convert('L')
        barcodes = pyzbar.decode(gray)
        return barcodes[0].data.decode('utf-8') if barcodes else None
    except Exception as e:
        logging.error(f"Ошибка декодирования: {e}")
        return None
