#!/usr/bin/env bash
set -euo pipefail
PORT=18080
while [[ $# -gt 0 ]]; do case "$1" in --port) PORT="$2"; shift 2 ;; *) exit 2;; esac; done
PID_FILE="/tmp/mitm-rewrite-${PORT}.pid"
[[ -f "$PID_FILE" ]] || { echo "not running"; exit 0; }
PID="$(cat "$PID_FILE")"
kill "$PID" >/dev/null 2>&1 || true
sleep 1
kill -9 "$PID" >/dev/null 2>&1 || true
rm -f "$PID_FILE"
echo "stopped pid=$PID port=$PORT"
