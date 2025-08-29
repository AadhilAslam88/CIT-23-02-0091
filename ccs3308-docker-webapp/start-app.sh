#!/usr/bin/env bash
set -euo pipefail

echo "[start] Starting services with Docker Compose..."
docker compose up -d

# Optional: wait for /health to respond
echo "[start] Waiting for web healthcheck..."
set +e
for i in {1..30}; do
  code=$(curl -s -o /dev/null -w "%{http_code}" http://localhost:5000/health || true)
  if [ "$code" = "200" ]; then
    echo "[start] Web service is healthy."
    break
  fi
  sleep 1
done
set -e

echo "The app is available at http://localhost:5000"
