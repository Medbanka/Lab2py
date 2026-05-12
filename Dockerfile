# 3. Базовий образ: ОС Linux (Debian-based) та Python 3.11
FROM python:3.11-slim

# 4. В корні файлової системи контейнера створити папку
WORKDIR /dynnik

# 5. Скопіювати програму та залежності в контейнер у створену папку
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY main.py .

# 6. Запустити програму із контейнера
CMD ["python", "main.py"]
