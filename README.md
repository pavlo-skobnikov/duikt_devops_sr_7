# Messages Flask Web Server with Postgres

## Setup

### 1. Configure Environment Variables

Copy the `.env.example` file to `.env`:

```bash
cp .env.example .env
```

Edit `.env` and set your database credentials:

```bash
POSTGRES_USER=<DB_USER>
POSTGRES_PASSWORD=<DB_PASSWORD>
POSTGRES_DB=<DB_NAME>
APP_PORT=<PORT_ON_HOST>
DB_PORT=<PORT_ON_HOST>
```

### 2. Bring up the Environment

Build and/or run the Docker containers:

```bash
docker compose up --build
```

```bash
docker compose up -d --build
```

### Requests

#### Home Page

- http://127.0.0.1:<APP_PORT>

#### Messages API

- Retrieve all messages example:
 
```bash
curl http://127.0.0.1:<APP_PORT>/messages
```

- Add a new message example:

```bash
curl -X POST http://127.0.0.1:<APP_PORT>/messages \
  -H "Content-Type: application/json" \
  -d '{"name": "Andrew", "message": "Hi, everyone!"}'
```
