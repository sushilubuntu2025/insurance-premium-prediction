# FROM
FROM python:3.11-slim
# WORKDIR
WORKDIR /app

# COPY requirements.txt and install dependencies
COPY requirement.txt .
# RUN
RUN pip install --no-cache-dir -r requirement.txt

# COPY application code (REST CODE HERE)
COPY . .

# EXPOSE the application port
EXPOSE 8000

# CMD
CMD ["uvicorn","app:main","--host","0.0.0.0","--port","8000"]