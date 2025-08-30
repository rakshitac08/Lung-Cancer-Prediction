# Base image
FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Copy project files
COPY ./src ./src
COPY ./models ./models
COPY ./data ./data
COPY app.py .
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Set environment variable (optional)
ENV PYTHONPATH=/app

# Expose the port Flask will run on
EXPOSE 5000

# Run the Flask app
CMD ["python", "app.py"]
