#Adapted from class-7/lab/app/Dockerfile
#https://github.com/warestack/cc/blob/4fc02cfbd95d5840b660ebb96eff91c208904472/class-7/lab/app/Dockerfile#L4
#Changes: Change python version to match my tested version, changed module path and copeid whole app package.
#COPY source/destination syntax corrected with help from Claude (AI), 3 Dec 2026.

FROM python:3.14-slim
ENV DATABASE_PATH=/data/piazza.db
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]