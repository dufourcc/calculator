FROM python:3.13-slim
WORKDIR /app
COPY calculator.py batch_calculator.py batch_runner.py ./
ENTRYPOINT ["python", "batch_runner.py"]