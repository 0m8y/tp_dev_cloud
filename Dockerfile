FROM python:3.11-slim

WORKDIR /app

COPY poc/main.py ./main.py
COPY poc/requirements.txt ./requirements.txt

RUN pip install --no-cache-dir -r requirements.txt

ENV DB_PATH=database/instruments.db

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

