FROM python:3.14-slim

RUN apt-get update && apt-get install -y --no-install-recommends ttyd \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY . .
RUN pip install --no-cache-dir -r requirements.txt

ENV PYTHONUNBUFFERED=1

CMD ["sh", "-c", "ttyd -W -p ${PORT:-10000} python main.py"]

