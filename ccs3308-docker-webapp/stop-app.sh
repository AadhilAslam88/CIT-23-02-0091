#!/usr/bin/env bash
set -euo pipefail

echo "[stop] Stopping services without deleting data..."
docker compose stop

echo "[stop] Status:"
docker compose ps
