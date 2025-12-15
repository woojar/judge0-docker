FROM python:3.9-slim

# Install system dependencies and language interpreters
RUN apt-get update && apt-get install -y \
    curl \
    default-jdk \
    g++ \
    && curl -sL https://deb.nodesource.com/setup_18.x | bash - \
    && apt-get install -y nodejs \
    && rm -rf /var/lib/apt/lists/*

# Set JAVA_HOME environment variable
ENV JAVA_HOME=/usr/lib/jvm/default-java

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY worker/ .

CMD ["python", "main.py"]
