#!/usr/bin/env bash
set -euo pipefail
PORT=18080
RULES=""
LOG_FILE="/tmp/mitm-rewrite.log"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ADDON="${SCRIPT_DIR}/rewrite_addon.py"
while [[ $# -gt 0 ]]; do
  case "$1" in
    --port) PORT="$2"; shift 2 ;;
    --rules) RULES="$2"; shift 2 ;;
    --log) LOG_FILE="$2"; shift 2 ;;
    *) echo "Unknown arg: $1"; exit 2 ;;
  esac
done
PID_FILE="/tmp/mitm-rewrite-${PORT}.pid"
if [[ -f "$PID_FILE" ]] && kill -0 "$(cat "$PID_FILE")" 2>/dev/null; then
  echo "already running on port $PORT pid=$(cat "$PID_FILE")"; exit 0
fi
command -v mitmdump >/dev/null 2>&1 || { echo "mitmdump not found" >&2; exit 1; }
nohup mitmdump --listen-host 127.0.0.1 --listen-port "$PORT" -s "$ADDON" --set "rewrite_rules=$RULES" >"$LOG_FILE" 2>&1 &
PID=$!; echo "$PID" > "$PID_FILE"; sleep 1
kill -0 "$PID" 2>/dev/null && echo "started mitm-rewrite pid=$PID port=$PORT log=$LOG_FILE"
