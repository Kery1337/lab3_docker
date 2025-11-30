# Використовуємо Python 3.11під Linux
FROM python:3.11-alpine

# Вимикаємо кешування байткоду
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Створюємо папку
WORKDIR /maslyanko

# Копіюємо файли в паку
COPY . /maslyanko/

# Встановлюємо бібліотеки
RUN pip install --no-cache-dir -r requirements.txt

# Запускаємо програму
CMD ["python", "lab2.py"]