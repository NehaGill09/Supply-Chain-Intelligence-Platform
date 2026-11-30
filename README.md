# Supply Chain Intelligence Platform

A full-stack portfolio project for inventory visibility, demand forecasting, supplier risk scoring, and replenishment recommendations.

> Portfolio prototype using synthetic data only. Not connected to real ERP/WMS systems.

## Stack
- **API:** Python 3.12, FastAPI, Pydantic
- **Analytics:** pandas, NumPy (forecasting baseline)
- **Database:** PostgreSQL schema included; SQLite-friendly demo mode
- **Frontend:** Vanilla HTML/CSS/JS dashboard (lightweight, no build step)
- **DevOps:** Docker Compose, GitHub Actions

## Features
- KPI overview: inventory value, SKU count, low-stock items, estimated stockout risk
- Product and inventory API endpoints
- Reorder suggestions based on average daily demand, lead time, safety stock, and current inventory
- Supplier risk score from on-time delivery, defect rate, and lead-time variability
- Demand forecast baseline using a moving average
- Filterable inventory dashboard and risk table
- API health endpoint and automated tests

## Quick start (local)
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate | macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn backend.app:app --reload
```
Open http://127.0.0.1:8000 for the dashboard and http://127.0.0.1:8000/docs for API docs.

## Docker
```bash
docker compose up --build
```

## API
| Endpoint | Description |
|---|---|
| `GET /api/health` | Health status |
| `GET /api/kpis` | Summary KPIs |
| `GET /api/inventory` | Inventory rows; supports `?q=` search |
| `GET /api/reorder` | Prioritized replenishment recommendations |
| `GET /api/suppliers` | Supplier scorecards |
| `GET /api/forecast/{sku}` | 14-day baseline forecast |

## Method notes
- Demo inventory and transaction records are synthetic.
- Stockout risk is a heuristic ranking, not a calibrated probability.
- Forecasting uses a moving-average baseline for transparency; it is not a production forecasting model.
- Supplier score is a weighted heuristic. See `docs/metrics.md`.
- PostgreSQL DDL is provided in `database/schema.sql`; this initial app uses bundled CSV data for a frictionless demo.

## Project map
```
backend/       FastAPI routes and business logic
data/          synthetic inventory and supplier CSVs
database/      PostgreSQL schema
frontend/      dashboard static assets
docs/         metric definitions and architecture notes
tests/        API and calculation tests
```

## Dashboard preview

![Illustrative SupplyLens dashboard preview](screenshots/dashboard-preview.svg)

This preview is a designed mockup of the interface. The actual interactive dashboard is served by FastAPI when you run the project.

## Roadmap
- [ ] PostgreSQL repository layer and migration workflow
- [ ] Kafka inventory events and consumer
- [ ] dbt analytics models
- [ ] Forecast evaluation (MAE/MAPE) with seasonal baseline
- [ ] Role-based access control
- [ ] Deploy demo to a cloud host

## License
MIT


## Version 2 infrastructure update
Compose now provisions **PostgreSQL 16** and a **Kafka broker** alongside the API. The API health endpoint performs a PostgreSQL connectivity check when `DATABASE_URL` is configured and the driver is installed. The inventory API still reads synthetic CSV data; PostgreSQL is not yet the source of application inventory data, and Kafka is provisioned but no event producer/consumer is wired yet.

- Compose PostgreSQL host port: 5433
- Compose Kafka external port: 9094 (container internal listener 9092)
- Forecast chart: choose between the two sample SKUs to change the forecast series
- Architecture preview: [V2 architecture](screenshots/v2-architecture.svg)
- Details: [PostgreSQL setup](docs/postgres-setup.md), [deployment notes](docs/deployment.md), [V2 roadmap](docs/roadmap-v2.md)

**Status transparency:** Infrastructure services are configured but not runtime-tested in this environment. No cloud deployment has been performed.
