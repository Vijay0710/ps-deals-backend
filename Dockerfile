FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
# $PORT is a variable Google Cloud assigns automatically
CMD uvicorn main:app --host 0.0.0.0 --port $PORT