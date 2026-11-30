# Streaming/data engineering roadmap

Kafka and dbt are planned, not implemented in this release. Suggested next increment:
1. Add Kafka broker + topic `inventory.events`.
2. Implement Python producer/consumer and idempotent event handling.
3. Load raw events to Postgres `inventory_transactions`.
4. Create dbt staging and marts; add tests for accepted values, unique keys, and relationships.
