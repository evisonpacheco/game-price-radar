FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \    
    PYTHONDONTWRITEBYTECODE=1 \    
    POETRY_VIRTUALENVS_CREATE=false

RUN pip install --no-cache-dir "poetry>=2,<3"

WORKDIR /code

# copia so as dependencias antes do codigo pra o docker reaproveitar essa camada;
# senao qualquer mudanca num .py reinstala tudo

COPY pyproject.toml poetry.lock ./

RUN poetry install --no-root --no-interaction

COPY . .