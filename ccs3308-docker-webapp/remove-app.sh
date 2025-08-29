#!/usr/bin/env bash
set -euo pipefail

NET_NAME="ccs3308-net"
VOL_NAME="pgdata"

echo "[remove] Bringing down Compose stack and removing containers/images created locally..."
docker compose down --rmi local

echo "[remove] Removing named volume '${VOL_NAME}' (this DELETES persistent data)..."
docker volume rm -f "${VOL_NAME}" 2>/dev/null || true

echo "[remove] Removing network '${NET_NAME}'..."
docker network rm "${NET_NAME}" 2>/dev/null || true

echo "[remove] Done."
