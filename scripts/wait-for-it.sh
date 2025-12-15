#!/usr/bin/env bash

# Use this script to wait for a service to become available
# Usage: ./wait-for-it.sh host:port [-t timeout] [-- command args]
# Example: ./wait-for-it.sh db:5432 -- echo "Database is up"

set -e

TIMEOUT=15
WAITFORIT_CMD="nc -z"

while [[ $# -gt 0 ]]; do
  case "$1" in
    *:* )
      HOSTPORT=(${1//:/ })
      HOST=${HOSTPORT[0]}
      PORT=${HOSTPORT[1]}
      shift
      ;;
    -t)
      TIMEOUT="$2"
      shift 2
      ;;
    --)
      shift
      CMD=("$@")
      break
      ;;
    *)
      echo "Invalid argument: $1"
      exit 1
      ;;
  esac
done

if [ -z "$HOST" ] || [ -z "$PORT" ]; then
  echo "Error: you need to provide a host and port to wait for."
  exit 1
fi

echo "Waiting for $HOST:$PORT..."

for ((i=0; i<TIMEOUT; i++)); do
  if $WAITFORIT_CMD "$HOST" "$PORT"; then
    echo "$HOST:$PORT is available!"
    break
  fi
  sleep 1
done

if ! $WAITFORIT_CMD "$HOST" "$PORT"; then
  echo "Error: Timeout while waiting for $HOST:$PORT"
  exit 1
fi

if [ -n "$CMD" ]; then
  exec "${CMD[@]}"
fi