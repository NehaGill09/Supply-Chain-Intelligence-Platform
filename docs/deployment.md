# Deployment notes

This repository currently targets a local Docker Compose demo. No public live deployment is configured yet.

## Compose
`docker compose up --build` starts the API and PostgreSQL container. API data still comes from CSV demo files; Postgres is provisioned separately as a future integration step.

Before any public hosting: change demo DB credentials, use secrets/environment config, enable HTTPS, set allowed origins, add auth, and review logs/health checks.
