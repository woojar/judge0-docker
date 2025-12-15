#!/bin/bash

# Script to start the Judge0 platform using Docker
# This avoids the need for Node.js on the host system

echo "Starting Judge0 platform..."

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "Error: Docker is not installed. Please install Docker first."
    exit 1
fi

# Check if Docker Compose is installed (both versions)
if command -v docker-compose &> /dev/null; then
    DOCKER_COMPOSE_CMD="docker-compose"
elif docker compose version &> /dev/null; then
    DOCKER_COMPOSE_CMD="docker compose"
else
    echo "Error: Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

# Start all services
echo "Building and starting all services..."
$DOCKER_COMPOSE_CMD up --build -d

echo "Services started successfully!"
echo "Access the platform at: http://localhost"
echo "API endpoint: http://localhost:5000"
echo ""
echo "To stop the platform, run: $DOCKER_COMPOSE_CMD down"
