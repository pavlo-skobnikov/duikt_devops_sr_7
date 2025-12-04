# Use official Python base image.
FROM python:3.14-slim

# Set working directory inside the container.
WORKDIR /app

# Copy dependencies file.
COPY app/requirements.txt .

# Install all required dependencies.
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code inside the image.
COPY app/ ./app/

# Expose the port on which the application runs.
EXPOSE 5123

# Set the command to start the web application.
CMD ["python", "app/app.py"]
