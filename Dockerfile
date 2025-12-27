# 1️⃣ Base image: Python official image
FROM python:3.11-slim

# 2️⃣ Set working directory inside container
WORKDIR /app

# 3️⃣ Copy application code
COPY ./app /app

# 4️⃣ Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 5️⃣ Command to run app
CMD ["python", "main.py"]

