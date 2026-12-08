FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
COPY safety.py .
RUN pip install --no-cache-dir -r requirements.txt

COPY bank_api.py .

EXPOSE 8000

CMD ["uvicorn", "bank_api:app", "--host", "0.0.0.0", "--port", "8000"]