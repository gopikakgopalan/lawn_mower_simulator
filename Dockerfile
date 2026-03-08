FROM python:3.9-slim

WORKDIR /app

# Copy EVERYTHING first so we are sure requirements.txt is there
COPY . .

# Now install dependencies
RUN pip install --no-cache-dir -r requirements.txt

EXPOSE 8000

# Start the API Service
CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8000"]