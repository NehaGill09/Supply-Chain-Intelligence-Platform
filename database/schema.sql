-- PostgreSQL schema for the portfolio demo. Seed data is synthetic.
CREATE TABLE suppliers (
  supplier_id SERIAL PRIMARY KEY,
  name TEXT NOT NULL UNIQUE,
  on_time_pct NUMERIC(5,2) NOT NULL CHECK (on_time_pct BETWEEN 0 AND 100),
  defect_pct NUMERIC(5,2) NOT NULL CHECK (defect_pct >= 0),
  avg_lead_days NUMERIC(6,2) NOT NULL CHECK (avg_lead_days >= 0),
  lead_variability NUMERIC(6,2) NOT NULL DEFAULT 0
);
CREATE TABLE warehouses (
  warehouse_id SERIAL PRIMARY KEY,
  code TEXT NOT NULL UNIQUE,
  name TEXT NOT NULL,
  region TEXT
);
CREATE TABLE products (
  product_id SERIAL PRIMARY KEY,
  sku TEXT NOT NULL UNIQUE,
  name TEXT NOT NULL,
  category TEXT,
  supplier_id INTEGER REFERENCES suppliers(supplier_id),
  unit_cost NUMERIC(12,2) NOT NULL CHECK (unit_cost >= 0),
  avg_daily_demand NUMERIC(12,2) NOT NULL DEFAULT 0,
  lead_time_days INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE inventory_balances (
  product_id INTEGER REFERENCES products(product_id),
  warehouse_id INTEGER REFERENCES warehouses(warehouse_id),
  on_hand INTEGER NOT NULL CHECK (on_hand >= 0),
  reorder_point INTEGER NOT NULL CHECK (reorder_point >= 0),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  PRIMARY KEY (product_id, warehouse_id)
);
CREATE TABLE inventory_transactions (
  transaction_id BIGSERIAL PRIMARY KEY,
  product_id INTEGER REFERENCES products(product_id),
  warehouse_id INTEGER REFERENCES warehouses(warehouse_id),
  transaction_type TEXT NOT NULL CHECK (transaction_type IN ('receipt','shipment','adjustment')),
  quantity INTEGER NOT NULL,
  occurred_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE TABLE sales_daily (
  sale_date DATE NOT NULL,
  product_id INTEGER REFERENCES products(product_id),
  units_sold INTEGER NOT NULL CHECK (units_sold >= 0),
  PRIMARY KEY (sale_date, product_id)
);
CREATE INDEX inventory_transactions_time_idx ON inventory_transactions(occurred_at);
CREATE INDEX products_category_idx ON products(category);
