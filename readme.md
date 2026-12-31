# System Design Lab

Hands-on system design practice: build, break, measure, improve.

## Progress
Level 0: missions 0.1 to 0.4 completed.

## Setup
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements-dev.txt

## Run the API
    cd services/api
    uvicorn main:app --port 8000

## Layout
- `services/api`: FastAPI application
- `experiments`: load test scripts
- `benchmarks`: test results
