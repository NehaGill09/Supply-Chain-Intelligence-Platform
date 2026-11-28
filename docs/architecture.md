# Architecture

The first iteration uses a compact monolithic FastAPI application to keep the demo easy to run and review. The UI is static HTML/CSS/JavaScript served by the API, and data are loaded from synthetic CSV files.

## Request flow
Browser → FastAPI route → service calculations → CSV demo data → JSON response → dashboard DOM rendering.

## Planned evolution
1. Move CSV demo reads behind repository interfaces.
2. Add PostgreSQL persistence and migrations.
3. Add event ingestion (Kafka) for inventory transactions.
4. Add dbt transformations and a forecasting evaluation module.
5. Containerize and deploy with environment-based config.

The current implementation intentionally does not claim to be a distributed production deployment.
