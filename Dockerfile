FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Botni ishga tushirish komandasi
CMD ["python", "app.py"]
