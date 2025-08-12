import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

class Config:
    API_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
    DATA_FILE = str(Path('data/serial_numbers.txt').absolute())
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
