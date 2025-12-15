#!/bin/bash

echo "Rebuilding and restarting judge0-api service..."

docker compose build judge0-api
docker compose up -d --force-recreate judge0-api
echo "Waiting for service to start..."
sleep 3
docker compose logs -f judge0-api


