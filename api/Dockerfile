FROM python:3.12-slim

WORKDIR /app

COPY api/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY api/main.py api/gds_experiences.py api/gds_experience_types.py api/gds_experience_seeds.py api/gds_experience_loader.py ./
COPY api/gds_algorithms ./gds_algorithms/
COPY docs/algorithms/gds_catalog.json ./docs/algorithms/gds_catalog.json

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
