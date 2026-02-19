FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY agent/ ./agent/

# Create output directory
RUN mkdir -p output

CMD ["python", "agent/main.py"]
