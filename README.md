# Piazza-coursework

A FastAPI and SQLAlchemy API for a Piazza-style discussion board. 

Users register, log in and then create posts under topics (Politics, Sport, Health, Tech) react with likes or dislikes, and comment. 

Posts expire after a time chosen by the author and are reported as live or expired. Expired posts cannot be reacted to or commented on.

## How to run locally

Utilise Python 3.10 or later and VS code. 

Open files with VS code.


## Activating the venv 
On macOS/Linux:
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

A missing variable causes KeyError: JWT_SECRET; set it before starting the app.

This router contains the registration and login endpoints.

POST /auth/register checks for duplicate emails, hashes the password, and stores the user.
response_model=schemas.UserResponse prevents the hashed password from being returned.
POST /auth/login finds the user by email.
verify_password(...) checks the submitted password.
If the login is correct, the API returns a bearer token.

## Running the server
From the project root, with the .venv active and JWT_SECRET set:

```
 uvicorn app.main:app --reload
```

## Where to open:

 Interactive API Docs : http://127.0.0.1:8000/docs


Setup and JWT secret steps adapted from Week 4 lab, Parts 1–3 (Birkbeck Advanced Cloud Computing)
-https://github.com/warestack/cc/blob/4fc02cfbd95d5840b660ebb96eff91c208904472/class-4/lab/part-1.md
-https://github.com/warestack/cc/blob/4fc02cfbd95d5840b660ebb96eff91c208904472/class-4/lab/part-2.md
-https://github.com/warestack/cc/blob/4fc02cfbd95d5840b660ebb96eff91c208904472/class-4/lab/part-3.md