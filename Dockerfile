# Use the official Python Alpine image (smaller size)
FROM python:3.10-alpine

# Set environment variables using the recommended key=value format
ENV PYTHONUNBUFFERED=1
ENV FLASK_APP=app.py

# Create and set the working directory
WORKDIR /usr/src/app

# --- FIX: COPY requirements.txt BEFORE running pip install ---
COPY requirements.txt .

# Install dependencies needed for Flask-SQLAlchemy (which uses SQLite/file operations)
# Then install Python packages from the copied requirements.txt
RUN apk update \
    && apk add --no-cache bash \
    && pip install --no-cache-dir -r requirements.txt

# Copy the application code
# Ensure templates are copied into the correct folder structure
COPY app.py .
COPY templates/ templates/

# Expose the port the app runs on
EXPOSE 5000

# Run the application using Flask's built-in server
CMD ["flask", "run", "--host=0.0.0.0", "--port=5000"]
