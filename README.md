# Messages Flask Web Server with Postgres

## Notes

### Bring up the Environment

```bash
docker compose up -d
```

### Requests

#### Home Page

- http://127.0.0.1:5123

#### Messages API

- Retrieve all messages (GET)
 
```bash
curl http://127.0.0.1:5123/messages
```

- Add a new message (POST)

```bash
curl -X POST http://127.0.0.1:5123/messages \
  -H "Content-Type: application/json" \
  -d '{"name": "Andrew", "message": "Hi, everyone!"}'
```
