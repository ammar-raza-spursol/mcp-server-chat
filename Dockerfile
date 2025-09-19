FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install Docker CLI (needed for MCP servers)
RUN curl -fsSL https://get.docker.com | sh

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY main.py .
COPY ingest_confluence.py .

# Expose the port
EXPOSE 8080

# Command to run the application
CMD ["python", "main.py"]
