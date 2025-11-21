FROM python:3.10-slim

WORKDIR /app

# Dependencies-ni o'rnatish
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Loyihani containerga nusxalash
COPY . .

# Polling botni ishga tushirish
CMD ["python", "app.py"]
