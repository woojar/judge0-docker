# Judge0 Docker Setup

This project provides a Dockerized setup for Judge0, an open-source online code execution system. The setup includes all necessary components to run Judge0, including the API, worker, Nginx, PostgreSQL, and Redis.

## Project Structure

The project consists of the following main components:

- **judge0-api**: The API service that handles code submissions and execution requests.
- **judge0-worker**: The worker service that executes the submitted code.
- **nginx**: A reverse proxy that routes requests to the API service.
- **postgres**: The PostgreSQL database used for storing submissions and results.
- **redis**: The Redis service used for managing task queues.
- **scripts**: Utility scripts, including one to wait for services to be ready.

## Getting Started

### Prerequisites

- Docker
- Docker Compose

### Setup

1. Clone the repository:

   ```
   git clone <repository-url>
   cd judge0-docker
   ```

2. Copy the example environment file:

   ```
   cp .env.example .env
   ```

3. Edit the `.env` file to configure your environment variables as needed.

### Running the Application

There are two ways to start the application:

#### Option 1: Using the provided script (Recommended)

We've provided a convenient script that checks for prerequisites and starts all services:

```
./start-platform.sh
```

This script will:
- Check if Docker and Docker Compose are installed
- Build the necessary Docker images
- Start all services in detached mode
- Display useful information for accessing the platform

#### Option 2: Manual command

To start the application manually, run the following command:

```
docker-compose up --build
```

This command will build the necessary Docker images and start all services defined in the `docker-compose.yml` file.

### Accessing the API

Once the services are running, you can access the Judge0 API at:

```
http://localhost:5000
```

### Stopping the Application

To stop the application, press `CTRL+C` in the terminal where the services are running, or run:

```
docker-compose down
```

## Usage

Refer to the Judge0 documentation for details on how to use the API for code execution and submission.

## Contributing

Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for details.
