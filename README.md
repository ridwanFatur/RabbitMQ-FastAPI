# RabbitMQ + FastAPI

A FastAPI service that also consumes messages from RabbitMQ (via `pika`) in a background thread.

## Project Structure

```
.
├── main.py              # Entry point: runs the FastAPI server and the RabbitMQ consumer
├── app/server.py        # FastAPI app factory + queue initialization
├── api/                 # HTTP routes
├── config/
│   ├── config.py        # Settings (loaded from .env)
│   ├── pika/            # RabbitMQ listener, message handler, MQ service
│   ├── logger/          # Logging config
│   └── dependencies/
├── common/utils/        # Shared logger
├── producer/app.py      # Standalone producer script for sending test messages
├── examples/            # Small standalone experiments
├── notebooks/           # Step-by-step notebooks
│   ├── 01_run_docker.ipynb
│   ├── 02_check_dependencies.ipynb
│   ├── 03_class_decorator.ipynb
│   └── 04_producer.ipynb
└── docker-compose.yml   # RabbitMQ (with management UI)
```

## Getting Started

```bash
# 1. Start RabbitMQ (management UI: http://localhost:15672, guest/guest)
docker compose up -d

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the service (API + consumer)
python3 main.py

# 4. In another terminal, send test messages
python3 producer/app.py
```

API: `GET http://localhost:<APP_PORT>/client?name=world`
