FROM python:3.12-slim

WORKDIR /app
COPY pyproject.toml README.md ./
COPY src ./src
COPY run_pipeline.py ./
COPY config ./config
COPY dashboards ./dashboards
COPY notebooks ./notebooks
RUN pip install --no-cache-dir -e . && pip install --no-cache-dir pytest
CMD ["python", "run_pipeline.py", "--profile", "fixture"]
