# Fix for "[Errno 2] No such file or directory: 'node'" Error

## Problem Description

When trying to start the Judge0 online compiling platform, you encountered the error:
```
[Errno 2] No such file or directory: 'node'
```

This error occurred because your host system did not have Node.js installed, but a command was trying to execute Node.js directly on the host rather than within the Docker containers.

## Root Cause Analysis

1. **Node.js Missing on Host**: Your system didn't have Node.js installed, which is required for building React applications.

2. **Incorrect Execution Method**: You were likely trying to run npm commands directly on the host system instead of using Docker.

3. **Docker-Based Architecture**: The Judge0 platform is designed to run entirely within Docker containers, where Node.js is available in the frontend build container.

## Solution Implemented

### 1. Created a Startup Script

A new script `start-platform.sh` was created that:
- Checks for Docker installation
- Handles both versions of Docker Compose (`docker-compose` and `docker compose`)
- Builds and starts all services using Docker
- Avoids the need for Node.js on the host system

### 2. Updated Documentation

The README.md file was updated with clear instructions on how to properly start the platform.

## How to Properly Run the Platform

### Option 1: Using the Provided Script (Recommended)
```bash
./start-platform.sh
```

### Option 2: Manual Command
```bash
docker compose up --build
```

## Verification

After implementing the fix:
- All services start successfully
- The frontend is accessible at http://localhost
- The API is accessible at http://localhost:5000
- No Node.js installation is required on the host system

## Why This Solution Works

1. **Containerization**: The solution leverages Docker containers where Node.js is pre-installed in the frontend build stage.

2. **Isolation**: All dependencies are contained within Docker images, eliminating host system dependency issues.

3. **Consistency**: The platform behaves the same way regardless of the host system configuration.

## Additional Notes

- You can stop the platform using: `docker compose down`
- All services run in detached mode, so they continue running in the background
- Logs can be viewed using: `docker compose logs -f [service-name]`

This solution ensures that the Judge0 platform runs correctly without requiring Node.js to be installed on your host system.
