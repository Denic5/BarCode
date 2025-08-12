# Используем официальный образ Python
FROM python:3.12

# Устанавливаем зависимости для pyzbar и Pillow
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    libzbar0 \
    libjpeg-dev \
    && rm -rf /var/lib/apt/lists/*

# Создаем рабочую директорию
WORKDIR /BarCode

# Копируем зависимости
COPY requirements.txt .

# Устанавливаем Python зависимости
RUN pip install --no-cache-dir -r requirements.txt

# Копируем весь проект
COPY . .


# Определяем параметры запуска контейнера
CMD [ "python", "__main__.py" ]
