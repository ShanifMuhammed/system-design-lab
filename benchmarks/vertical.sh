#!/usr/bin/env bash
set -e
CPUS=$1; WORKERS=$2; NAME=cpu$1-w$2
docker rm -f api >/dev/null 2>&1 || true
docker run -d --name api -p 127.0.0.1:8000:8000 \
  --cpuset-cpus=0,1 --cpus="$CPUS" --memory=512m lab-api:0.5 \
  uvicorn main:app --host 0.0.0.0 --port 8000 --workers "$WORKERS" --no-access-log
until curl -sf http://127.0.0.1:8000/ >/dev/null; do sleep 1; done
(sleep 30; docker stats --no-stream api) &
taskset -c 2,3 locust -f experiments/level-00-networking/locustfile.py \
  --headless --host http://127.0.0.1:8000 -u 100 -r 100 -t 60s \
  --processes 2 --only-summary --csv "benchmarks/$NAME"
wait