#!/usr/bin/env bash
set -euo pipefail

echo "Starting Wisecow HTTP server on port 4499..."
exec python3 /opt/wisecow/server.py
