FROM python:3.12-slim

WORKDIR /app

COPY pyproject.toml poetry.lock /app/

RUN pip install poetry \
    && poetry config virtualenvs.create false \
    && poetry install --no-root

COPY ./backend/src /app/backend/src

CMD ["python3", "backend/src/main.py"]

    