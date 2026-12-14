FROM python:3.12-slim
LABEL org.opencontainers.image.source="https://github.com/kyky13378/devops-ci-app"
RUN useradd --system --no-create-home app
# Gunicorn imports the WSGI object from app/app.py.
WORKDIR /app
COPY app/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt
COPY app/*.py ./app/
USER app
EXPOSE 5000
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--access-logfile", "-", "app.app:app"]
