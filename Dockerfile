# FROM python:3.12-slim

# RUN apt-get update && apt-get install -y \
#     libpq-dev gcc python3-dev && \
#     rm -rf /var/lib/apt/lists/*


# RUN pip install poetry

# WORKDIR /app

# COPY pyproject.toml poetry.lock ./

# RUN poetry config virtualenvs.create false && poetry install --no-interaction --no-ansi

# COPY . .

# ENTRYPOINT ["sh", "-c", "python manage.py migrate && python manage.py runserver 0.0.0.0:8000"]


FROM python:3

RUN apt-get update && apt-get install -y \
    libpq-dev gcc python3-dev && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY pyproject.toml poetry.lock ./

RUN pip install poetry

RUN poetry config virtualenvs.create false
RUN poetry lock && poetry install --no-root --no-interaction --no-ansi

COPY . .

WORKDIR /app/MIS

ENTRYPOINT ["sh", "-c", "python manage.py makemigrations && python manage.py migrate && python manage.py runserver 0.0.0.0:8000"]