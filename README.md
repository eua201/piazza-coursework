# Piazza-coursework

A FastAPI and SQLAlchemy API for a Piazza-style discussion board. 

Users register, log in and then create posts under topics (Politics, Sport, Health, Tech) react with likes or dislikes, and comment. 

Posts expire after a time chosen by the author and are reported as live or expired. Expired posts cannot be reacted to or commented on.

## How to run locally

Utilise Python 3.14 or later and VS code. 

Open files with VS code.


## Activating the venv 
On macOs/Linux:
```
python3 -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell:
```
python -m venv .venv
.venv\Scripts\Activate.ps1
```

## Install the dependencies from the requirements.txt

```
pip install -r requirements.txt
```

## Setting JWT_SECRET

Before starting the app, generate a secret:

```
python -c "import secrets; print(secrets.token_hex(32))"
```

Copy the result into an environment variable in the terminal where you run Uvicorn.

On macOS/Linux:
```
export JWT_SECRET="paste-your-generated-value-here"
```

On Windows PowerShell:
```
$env:JWT_SECRET = "paste-your-generated-value-here"
```

Keep the value private and reuse it after restarting the terminal. Changing it invalidates existing tokens. 

If JWT_SECRET is missing, you'll get a KeyError; set it before starting the app.


## Running the server
From the project root, with the .venv active and JWT_SECRET set:

```
 uvicorn app.main:app --reload
```

## Where to open:

 Interactive API Docs : http://127.0.0.1:8000/docs
 
## Running the tests

Tests use pytest, run from the project root with venv active.

```
python -m pytest -v
```

The server does not need to be running for tests.

Tests use a test-only secret and a temporary database set in tests/conftest.py, so they need no .env or cloud access and leave app/piazza.db untouched.


## Running with Docker (Intended Commands as the image was not built or pushed during this project)

Build command: 
```
docker build -t piazza-api:1.0 .
```
Run the container:
Linux and macOs
```
docker run --rm -p 8000:8000 \
  -e JWT_SECRET="replace-with-a-long-random-value" \
  -v piazza-data:/data \
  piazza-api:1.0
```

Windows PowerShell: use a backtick (`) instead of a backslash at the end of each line.


Pass JWT_SECRET as an environment variable (-e) at runtime; it is not stored in the image. Mount a volume /data to match the DATABASE_PATH in the Dockerfile, --rm removes the container when it stops and the volume stays.


## Kubernetes
Deployment to GKE was not completed for submission.




Setup and JWT secret steps adapted from Week 4 lab, Parts 1–3 (Birkbeck Advanced Cloud Computing)
- https://github.com/warestack/cc/blob/4fc02cfbd95d5840b660ebb96eff91c208904472/class-4/lab/part-1.md
- https://github.com/warestack/cc/blob/4fc02cfbd95d5840b660ebb96eff91c208904472/class-4/lab/part-2.md
- https://github.com/warestack/cc/blob/4fc02cfbd95d5840b660ebb96eff91c208904472/class-4/lab/part-3.md

Docker run command adapted from
 - https://github.com/warestack/cc/blob/4fc02cfbd95d5840b660ebb96eff91c208904472/class-6/lab/part-2.md
