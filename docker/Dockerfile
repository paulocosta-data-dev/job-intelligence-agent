FROM python:3.11-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# copiar primeiro os ficheiros necessários
COPY ../requirements.txt .
COPY ../pyproject.toml .
COPY ../src ./src

# instalar dependências
RUN pip install --no-cache-dir -r requirements.txt

# instalar package local
RUN pip install -e .

CMD ["tail", "-f", "/dev/null"]