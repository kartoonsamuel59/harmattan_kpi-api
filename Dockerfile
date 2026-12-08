FROM python:3.12-slim
WORKDIR /app
ENV PYTHONUNBUFFERED=1
COPY app.py .
COPY kpi.csv .
EXPOSE 5000
CMD ["python3", "app.py"]
