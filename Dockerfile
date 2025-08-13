FROM python:3.11-slim-bookworm as base

RUN apt-get update
RUN apt-get install -y --no-install-recommends apt-utils && \
    apt-get install -y --no-install-recommends netcat-traditional

WORKDIR /app

ENV VIRTUAL_ENV=/opt/venv
RUN python3 -m venv $VIRTUAL_ENV
ENV PATH="$VIRTUAL_ENV/bin:$PATH"

COPY requirements.txt .
RUN pip3 install -r requirements.txt

# Copiar pastas com definições de serviços e scripts auxiliares
COPY service service
COPY serviceA serviceA
# COPY test test

# 
COPY config.yaml config.yaml
COPY run_nameko.py run_nameko.py

# Expor porta caso usar comunicações com entrypoints do tipo HTTP
EXPOSE 8000

# Run microsservice
# Não mais necessário - rodar comando direto do docker-compose
# CMD ["python3", "run_nameko.py", "run", "--config", "config.yaml", "service.service"]