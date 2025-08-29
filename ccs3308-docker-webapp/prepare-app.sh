#!/usr/bin/env bash
set -euo pipefail

APP_NAME="ccs3308-docker-webapp"
NET_NAME="ccs3308-net"
VOL_NAME="pgdata"

echo "[prepare] Checking Docker and Compose..."
docker --version >/dev/null
docker compose version >/dev/null

echo "[prepare] Creating network '${NET_NAME}' if missing..."
docker network inspect "${NET_NAME}" >/dev/null 2>&1 || docker network create "${NET_NAME}"

echo "[prepare] Creating named volume '${VOL_NAME}' if missing..."
docker volume inspect "${VOL_NAME}" >/dev/null 2>&1 || docker volume create "${VOL_NAME}"

echo "[prepare] Building web image..."
docker compose build

echo "[prepare] Done."
