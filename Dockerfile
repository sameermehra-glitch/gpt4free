
FROM python:3.11-slim

WORKDIR /app

COPY . .

RUN pip install --no-cache-dir -r requirements.txt

RUN pip install --no-cache-dir -e .

EXPOSE 8080

CMD ["sh", "-c", "python -m g4f.cli gui --host 0.0.0.0 --port ${PORT:-10000}"]
