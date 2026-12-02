FROM python:3.14-slim

ADD --chmod=755 https://github.com/tsl0922/ttyd/releases/download/1.7.7/ttyd.x86_64 /usr/local/bin/ttyd

WORKDIR /app
COPY . .
RUN pip install --no-cache-dir -r requirements.txt

ENV PYTHONUNBUFFERED=1
ENV LANG=C.UTF-8

CMD ["sh", "-c", "ttyd -W -p ${PORT:-10000} python main.py"]