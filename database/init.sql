-- PostgreSQL bootstrap: creates the schema and demo rows. All seed data is synthetic.
CREATE TABLE IF NOT EXISTS suppliers (
 id SERIAL PRIMARY KEY, name TEXT NOT NULL UNIQUE, on_time_pct NUMERIC(5,2) NOT NULL CHECK(on_time_pct BETWEEN 0 AND 100),
 defect_pct NUMERIC(5,2) NOT NULL CHECK(defect_pct >= 0), avg_lead_days NUMERIC(6,2) NOT NULL, lead_variability NUMERIC(6,2) NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS warehouses (id SERIAL PRIMARY KEY, code TEXT UNIQUE NOT NULL, name TEXT NOT NULL, region TEXT);
CREATE TABLE IF NOT EXISTS products (id SERIAL PRIMARY KEY, sku TEXT UNIQUE NOT NULL, name TEXT NOT NULL, category TEXT,
 supplier_id INT REFERENCES suppliers(id), unit_cost NUMERIC(12,2) NOT NULL, avg_daily_demand NUMERIC(12,2) NOT NULL DEFAULT 0, lead_time_days INT NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS inventory_balances (product_id INT REFERENCES products(id), warehouse_id INT REFERENCES warehouses(id),
 on_hand INT NOT NULL CHECK(on_hand >= 0), reorder_point INT NOT NULL CHECK(reorder_point >= 0), updated_at TIMESTAMPTZ DEFAULT NOW(), PRIMARY KEY(product_id,warehouse_id));
CREATE TABLE IF NOT EXISTS inventory_transactions (id BIGSERIAL PRIMARY KEY, product_id INT REFERENCES products(id), warehouse_id INT REFERENCES warehouses(id),
 transaction_type TEXT NOT NULL CHECK(transaction_type IN ('receipt','shipment','adjustment')), quantity INT NOT NULL, occurred_at TIMESTAMPTZ DEFAULT NOW());
CREATE TABLE IF NOT EXISTS sales_daily (sale_date DATE NOT NULL, product_id INT REFERENCES products(id), units_sold INT NOT NULL CHECK(units_sold >= 0), PRIMARY KEY(sale_date,product_id));
