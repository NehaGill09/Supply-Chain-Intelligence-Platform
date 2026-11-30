# PostgreSQL local environment

Compose starts PostgreSQL 16 on host port 5433 and initializes the schema from `database/init.sql`.

- Database: supplylens
- User: supplylens
- Demo password: supplylens_demo_pw (local demo only; replace for any real deployment)
- Host port: 5433

The API still reads the bundled synthetic CSV files; the database service and schema are provisioned as the next integration milestone, not yet wired into API persistence. To connect manually: `psql postgresql://supplylens:supplylens_demo_pw@localhost:5433/supplylens`.
