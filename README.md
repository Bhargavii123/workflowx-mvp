# WorkFlowX MVP

A 12-microservice enterprise workflow automation demo.

## Prerequisites
- Docker Desktop (or Docker Engine) with Docker Compose
- A modern browser

## Run the whole application
From this directory:

```bash
docker compose up --build
```

Open http://localhost:8080

The API docs for each service are available at:
- Identity: http://localhost:8001/docs
- Organization: http://localhost:8002/docs
- Workflow definitions: http://localhost:8003/docs
- Requests: http://localhost:8004/docs
- Workflow engine: http://localhost:8005/docs
- Rules engine: http://localhost:8006/docs
- Tasks: http://localhost:8007/docs
- Approvals: http://localhost:8008/docs
- Documents: http://localhost:8009/docs
- Notifications: http://localhost:8010/docs
- Audit: http://localhost:8011/docs
- Reporting: http://localhost:8012/docs

## Demo scenario
1. Open http://localhost:8080.
2. Submit a purchase request with amount 25000.
3. The workflow engine asks the Rules Engine for approvers.
4. A Manager task is created.
5. Click Approve. A Finance task should appear.
6. Click Approve again. The request should become APPROVED.
7. Refresh the audit, notifications and reporting panels.

Try an amount of 5000: only Manager approval is required.
Try rejecting an approval: the request becomes REJECTED.

## Stop
```bash
docker compose down
```

## Important MVP limitations
- This is a demonstration scaffold, not production-ready software.
- Data is in memory and resets when containers restart.
- Demo login returns a sample token; it does not implement secure password storage or token enforcement.
- Document service stores metadata only; it does not upload file bytes to S3 yet.
- The workflow engine keeps process state in memory. Do not scale it to multiple replicas until state is moved to a shared database.
- The browser UI calls localhost ports directly for this local demo. Production should use HTTPS and a single ingress/API gateway.
- Configure CORS, real authentication, database persistence, secrets, TLS, retries, idempotency and authorization before production.
- Never commit AWS credentials or real employee information.

## Repository layout
- `services/`: 12 independent FastAPI services, each with a Dockerfile.
- `frontend/`: simple web UI.
- `docker-compose.yml`: local multi-container environment.
- `kubernetes/`: deployment starter manifests (to be added/expanded for AWS deployment).
