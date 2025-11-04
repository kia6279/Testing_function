FROM python:3.11-slim

WORKDIR /app

## install and update the depencies because of the requirement
# RUN apt-get update && \
#     apt-get install -y --no-install-recommends \
#         gcc \
#         python3-dev \
#         libpq-dev && \
#     apt-get clean && \
#     rm -rf /var/lib/apt/lists/*

## copys the requiremt to the working dir /app
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

## copys the all directory to the working dir /app
COPY . .


CMD ["gunicorn", "main:app", "--workers", "4", "--worker-class", "uvicorn.workers.UvicornWorker", "--bind", "0.0.0.0:5000"]

EXPOSE 5000
