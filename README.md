# IS601 Module 14 – Calculations App

This FastAPI app lets users register, log in, and manage their own calculation history. Users can add a calculation, browse their history, view a result, edit the inputs, and delete a record.

## Run the app

From the repository root, with Docker Desktop running:

```bash
docker compose up -d --build
```

Open http://localhost:8000, register an account, and log in. To try the calculator, select Addition and enter `8,2`. The history should show a result of `10`.

To stop the app:

```bash
docker compose down
```

## Run the tests locally

These commands are for Ubuntu or WSL with Python 3.11, venv, and Docker installed. Run them from the repository root. The tests reset tables, so use the dedicated `fastapi_test_db` database.

```bash
docker compose up -d --wait db
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m playwright install --with-deps chromium
export DATABASE_URL='postgresql://postgres:postgres@localhost:5432/fastapi_test_db'
python -m pytest tests/unit tests/integration tests/e2e
```

The browser tests check the login redirect, the full calculation workflow, invalid input, and the message shown when saving fails.

## Docker Hub

https://hub.docker.com/r/xdu7/assignment14

GitHub Actions runs the tests and scans the image with Trivy before publishing it. Each successful deployment publishes a `latest` tag and a tag matching the Git commit.
