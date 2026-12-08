# Stage 1: сборка зависимостей в отдельное виртуальное окружение
FROM python:3.11-slim AS builder

WORKDIR /build

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Stage 2: минимальный финальный образ без root-прав (NFR-013)
FROM python:3.11-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PATH="/opt/venv/bin:$PATH" \
    FLASK_ENV=production

RUN groupadd --gid 10001 appgroup && \
    useradd --uid 10001 --gid appgroup --shell /bin/false --create-home appuser

COPY --from=builder /opt/venv /opt/venv
COPY --chown=appuser:appgroup . .

RUN mkdir -p /app/static/uploads && chown -R appuser:appgroup /app/static/uploads

USER appuser

EXPOSE 5000

CMD ["python", "-m", "flask", "--app", "app:app", "run", "--host=0.0.0.0", "--port=5000"]
