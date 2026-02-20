FROM python:3.9-slim

WORKDIR /app

# Primeiro copiamos apenas o arquivo de dependências
COPY requirements.txt .

# Agora instalamos (o Docker vai encontrar o arquivo agora)
RUN pip install --no-cache-dir -r requirements.txt

# Por fim, copiamos o resto do código
COPY . .

CMD ["python", "app.py"]