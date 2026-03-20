#!/usr/bin/env bash
set -euo pipefail
PORT=18080
while [[ $# -gt 0 ]]; do case "$1" in --port) PORT="$2"; shift 2 ;; *) exit 2;; esac; done
PID_FILE="/tmp/mitm-rewrite-${PORT}.pid"
[[ -f "$PID_FILE" ]] || { echo "status: stopped"; exit 0; }
PID="$(cat "$PID_FILE")"
kill -0 "$PID" 2>/dev/null && echo "status: running pid=$PID port=$PORT" || echo "status: stopped"
