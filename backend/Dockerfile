FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

COPY backend/pyproject.toml backend/pdm.lock ./
COPY backend/README.md ./

RUN pip install --no-cache-dir pdm && pdm install

COPY backend/src ./src

EXPOSE 8000

CMD ["pdm", "run", "python", "-m", "user_backend"]
